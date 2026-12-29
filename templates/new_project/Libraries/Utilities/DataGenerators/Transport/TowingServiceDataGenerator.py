import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TowingServiceDataGenerator:
    """
    Robot Framework library for towing-service test data: towing companies, tow
    trucks, drivers, towing requests, dispatches, roadside assistance calls,
    impound records and invoices.

    Examples:
    | ${company}= | Generate Towing Company | city=Riyadh |
    | ${truck}= | Generate Tow Truck | company=${company} | truck_class=Flatbed |
    | ${request}= | Generate Towing Request | company=${company} | vehicle_make=Toyota |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICE_TYPES = ["Flatbed Towing", "Wheel-Lift Towing", "Hook & Chain Towing", "Roadside Assistance", "Jump Start", "Flat Tire Change", "Fuel Delivery", "Lockout Service", "Winch-Out Recovery", "Accident Recovery", "Luxury Vehicle Transport", "Heavy Truck Towing", "Motorcycle Towing", "Long-Distance Towing"]
    TRUCK_CLASSES = ["Light-Duty Flatbed", "Medium-Duty Flatbed", "Heavy-Duty Wrecker", "Wheel-Lift Truck", "Hook & Chain Truck", "Integrated Tow Truck", "Rotator Recovery Truck", "Motorcycle Carrier", "Service Van"]
    VEHICLE_TYPES = ["Sedan", "SUV", "Pickup", "Crossover", "Hatchback", "Minivan", "Luxury Car", "Sports Car", "Motorcycle", "Box Truck", "Bus", "Heavy Truck"]
    VEHICLE_CONDITIONS = ["Operable", "Disabled", "Accident Damage", "Flat Tire", "Dead Battery", "Engine Failure", "Locked Out", "Stuck in Sand", "Flood Damage", "Electrical Fault"]
    REQUEST_STATUSES = ["new", "new", "assigned", "assigned", "en_route", "on_scene", "loading", "in_transit", "delivered", "delivered", "completed", "cancelled"]
    DISPATCH_STATUSES = ["queued", "assigned", "assigned", "accepted", "en_route", "on_scene", "completed", "completed", "cancelled", "failed"]
    ROADSIDE_TYPES = ["Jump Start", "Flat Tire Change", "Fuel Delivery", "Lockout Service", "Battery Replacement", "Tire Inflation", "Coolant Top-Up", "Winch-Out", "Vehicle Recovery"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    HIGHWAYS = ["Highway 40", "Highway 65", "Highway 5", "Highway 10", "Highway 15", "Highway 80", "Highway 95"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["Al Noor Towing", "Desert Recovery", "Riyadh Roadside Rescue", "Fast Tow Services", "Gulf Towing & Recovery", "Highway Angels Towing", "Kingdom Tow", "Swift Recovery"]
    VEHICLE_MAKES = ["Toyota", "Hyundai", "Nissan", "Honda", "Chevrolet", "Ford", "Kia", "Mitsubishi", "GMC", "BMW", "Mercedes-Benz", "Lexus"]
    TRUCK_MAKES = ["Isuzu", "Mitsubishi Fuso", "Hino", "Ford", "Ram", "Chevrolet", "Mercedes-Benz", "Volvo", "MAN", "Dongfeng"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(TowingServiceDataGenerator.FIRST_NAMES)} {random.choice(TowingServiceDataGenerator.LAST_NAMES)}"

    @keyword("Get Towing Service Types")
    def get_towing_service_types(self):
        """Returns supported towing and roadside service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Towing Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Get Towing Vehicle Types")
    def get_towing_vehicle_types(self):
        """Returns supported vehicle types served by towing companies.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Towing Vehicle Types |
        """
        return list(self.VEHICLE_TYPES)

    @keyword("Generate Towing Company")
    def generate_towing_company(self, name=None, city=None, status=None):
        """Generates a towing company with fleet, coverage, services, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``dispatch_manager``, ``city``, ``district``, ``address``, ``phone``, ``hotline``, ``email``, ``website``, ``license_number``, ``license_expiry``, ``founded_year``, ``yard_area_sqm``, ``trucks_count``, ``drivers_count``, ``dispatch_agents_count``, ``truck_classes``, ``services``, ``coverage_cities``, ``coverage_radius_km``, ``operates_24_7``, ``average_response_minutes``, ``on_time_arrival_percent``, ``base_hook_fee``, ``per_km_rate``, ``after_hours_surcharge_percent``, ``night_rate_multiplier``, ``waiting_fee_per_hour``, ``storage_fee_per_day``, ``currency``, ``cash_accepted``, ``card_accepted``, ``insurance_approved``, ``insurance_partners``, ``gps_tracking``, ``app_dispatch``, ``photo_reports``, ``impound_lot``, ``impound_capacity``, ``customer_rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Towing Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        return {
            "company_id": f"twco_{secrets.token_hex(4)}",
            "company_code": f"TOW-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "dispatch_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Industrial Road', 'King Fahd Road', 'Olaya Street', 'Highway 40'])} , {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "hotline": f"920{random.randint(100000, 999999)}",
            "email": f"dispatch_{secrets.token_hex(3)}@towing.example.sa",
            "website": f"https://www.towing_{secrets.token_hex(2)}.example.sa",
            "license_number": f"MOT-TOW-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 1000))).isoformat(),
            "founded_year": random.randint(2005, 2024),
            "yard_area_sqm": round(random.uniform(500, 8000), 1),
            "trucks_count": random.randint(1, 35),
            "drivers_count": random.randint(2, 60),
            "dispatch_agents_count": random.randint(1, 12),
            "truck_classes": random.sample(self.TRUCK_CLASSES, k=random.randint(2, 6)),
            "services": random.sample(self.SERVICE_TYPES, k=random.randint(6, 12)),
            "coverage_cities": random.sample(self.CITIES, k=random.randint(1, 5)),
            "coverage_radius_km": random.choice([30, 50, 100, 150, 250]),
            "operates_24_7": random.choice([True, True, False]),
            "average_response_minutes": random.randint(15, 75),
            "on_time_arrival_percent": round(random.uniform(78, 98), 1),
            "base_hook_fee": round(random.uniform(80, 250), 2),
            "per_km_rate": round(random.uniform(3, 15), 2),
            "after_hours_surcharge_percent": random.choice([15, 25, 35, 50]),
            "night_rate_multiplier": round(random.uniform(1.2, 1.8), 2),
            "waiting_fee_per_hour": round(random.uniform(40, 120), 2),
            "storage_fee_per_day": round(random.uniform(30, 150), 2),
            "currency": "SAR",
            "cash_accepted": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "insurance_approved": random.choice([True, True, False]),
            "insurance_partners": random.sample(["Tawuniya", "Bupa", "MedGulf", "Al Rajhi Insurance", "Salama", "Walaa"], k=random.randint(0, 3)),
            "gps_tracking": random.choice([True, True, False]),
            "app_dispatch": random.choice([True, False]),
            "photo_reports": random.choice([True, True, False]),
            "impound_lot": random.choice([True, True, False]),
            "impound_capacity": random.randint(0, 120),
            "customer_rating": round(random.uniform(3.8, 5.0), 1),
            "reviews_count": random.randint(10, 2000),
            "status": status or random.choice(["active", "active", "active", "active", "busy", "limited_service", "inactive"]),
            "notes": random.choice(["", "Fast highway response", "24/7 dispatch", "Heavy recovery specialist", "Insurance approved", "New flatbed fleet", "Luxury transport available"]),
        }

    @keyword("Generate Tow Truck")
    def generate_tow_truck(self, company=None, truck_class=None, status=None):
        """Generates a tow truck with class, equipment, capacity, driver, location and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``truck_class`` (default ``None``): Optional truck class value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``truck_id``, ``truck_code``, ``name``, ``truck_class``, ``company_id``, ``company_name``, ``city``, ``make``, ``model``, ``year``, ``vin``, ``plate_number``, ``color``, ``tow_capacity_kg``, ``wheelbase``, ``winch_capacity_kg``, ``winch_cable_length_m``, ``flatbed``, ``underlift``, ``wheel_lift``, ``hook_chain``, ``boom_rotation_degree``, ``equipment``, ``gps_tracker``, ``dashcam``, ``radio``, ``fuel_type``, ``fuel_level_percent``, ``odometer_km``, ``registration_expiry``, ``insurance_valid``, ``last_maintenance_date``, ``next_maintenance_km``, ``assigned_driver_id``, ``assigned_driver_name``, ``current_location``, ``current_latitude``, ``current_longitude``, ``last_location_update``, ``tows_this_month``, ``customers_rating``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tow Truck |
        """
        company = company or self.generate_towing_company()
        truck_class = truck_class or random.choice(company.get("truck_classes", self.TRUCK_CLASSES))
        if truck_class not in self.TRUCK_CLASSES:
            truck_class = "Light-Duty Flatbed"
        heavy = "Heavy" in truck_class or "Rotator" in truck_class
        return {
            "truck_id": f"twtr_{secrets.token_hex(4)}",
            "truck_code": f"TRK-{random.randint(100, 999)}",
            "name": f"Tow Unit {random.randint(1, 99)}",
            "truck_class": truck_class,
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "city": company.get("city"),
            "make": random.choice(self.TRUCK_MAKES),
            "model": random.choice(["NPR", "Canter", "300 Series", "F-450", "Ram 5500", "Silverado 5500", "Atego", "FL", "TGM", "D9"]),
            "year": random.randint(2010, 2025),
            "vin": f"JT{random.randint(100000000000000, 999999999999999)}",
            "plate_number": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر'])}",
            "color": random.choice(["White", "Yellow", "Red", "Orange", "Blue", "Grey"]),
            "tow_capacity_kg": random.choice([3500, 5000, 7500, 10000, 15000, 25000, 40000, 65000]) if not heavy else random.choice([30000, 50000, 75000, 100000]),
            "wheelbase": random.choice(["Short", "Standard", "Long"]),
            "winch_capacity_kg": random.choice([2000, 3000, 5000, 8000, 12000, 20000]),
            "winch_cable_length_m": random.choice([20, 30, 40, 50]),
            "flatbed": "Flatbed" in truck_class or random.choice([False, True]),
            "underlift": "Rotator" in truck_class or random.choice([False, True]),
            "wheel_lift": "Wheel-Lift" in truck_class,
            "hook_chain": "Hook" in truck_class,
            "boom_rotation_degree": 360 if "Rotator" in truck_class else random.choice([0, 0, 0, 90]),
            "equipment": random.sample(["Light bar", "Winch", "Chain set", "Wheel lift", "Flatbed ramp", "Dollies", "Tire lift", "Air compressor", "Jump starter", "Fuel can", "Lockout kit", "Cone set", "Tow lights", "Fire extinguisher"], k=random.randint(5, 10)),
            "gps_tracker": random.choice([True, True, False]),
            "dashcam": random.choice([True, True, False]),
            "radio": random.choice([True, True, False]),
            "fuel_type": random.choice(["Diesel", "Diesel", "Gasoline"]),
            "fuel_level_percent": random.randint(10, 100),
            "odometer_km": random.randint(10000, 600000),
            "registration_expiry": (date.today() + timedelta(days=random.randint(-20, 500))).isoformat(),
            "insurance_valid": random.choice([True, True, True, False]),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "next_maintenance_km": random.randint(5000, 25000),
            "assigned_driver_id": f"twdv_{secrets.token_hex(3)}" if random.choice([True, True, False]) else None,
            "assigned_driver_name": self._person() if random.choice([False, True]) else None,
            "current_location": random.choice(self.CITIES),
            "current_latitude": round(random.uniform(18.0, 31.0), 5),
            "current_longitude": round(random.uniform(35.0, 50.0), 5),
            "last_location_update": self._iso(self._now() - timedelta(minutes=random.randint(1, 30))),
            "tows_this_month": random.randint(0, 150),
            "customers_rating": round(random.uniform(3.8, 5.0), 1),
            "currency": "SAR",
            "status": status or random.choice(["available", "available", "available", "dispatched", "on_job", "returning", "maintenance", "out_of_service"]),
            "notes": random.choice(["", "New hydraulic winch", "Heavy recovery unit", "Night shift truck", "Near highway", "Requires tire change"]),
        }

    @keyword("Generate Tow Truck Driver")
    def generate_tow_truck_driver(self, company=None, name=None, status=None):
        """Generates a tow truck driver with license, certifications, shift, performance and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``driver_id``, ``driver_code``, ``name``, ``gender``, ``company_id``, ``company_name``, ``city``, ``phone``, ``email``, ``national_id``, ``license_number``, ``license_class``, ``license_expiry``, ``license_valid``, ``experience_years``, ``certifications``, ``truck_classes_authorized``, ``assigned_truck_id``, ``shift``, ``on_call``, ``jobs_completed``, ``average_response_minutes``, ``on_time_rate_percent``, ``customer_rating``, ``reviews_count``, ``incidents_count``, ``vehicle_damage_claims``, ``medical_exam_valid``, ``hire_date``, ``languages``, ``emergency_contact_name``, ``emergency_contact_phone``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tow Truck Driver |
        """
        company = company or self.generate_towing_company()
        name = name or self._person()
        return {
            "driver_id": f"twdv_{secrets.token_hex(4)}",
            "driver_code": f"TD-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "male", "female"]),
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "city": company.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"driver_{secrets.token_hex(3)}@towing.example.sa",
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "license_number": f"DL-{random.randint(100000, 999999)}",
            "license_class": random.choice(["Light Truck", "Heavy Truck", "Heavy Truck + Trailer", "Commercial"]),
            "license_expiry": (date.today() + timedelta(days=random.randint(-30, 700))).isoformat(),
            "license_valid": random.choice([True, True, True, False]),
            "experience_years": random.randint(1, 25),
            "certifications": random.sample(["Towing Operator", "Heavy Recovery", "Flatbed Operation", "First Aid", "Defensive Driving", "Hazmat Awareness", "Customer Service"], k=random.randint(2, 5)),
            "truck_classes_authorized": random.sample(self.TRUCK_CLASSES, k=random.randint(2, 5)),
            "assigned_truck_id": f"twtr_{secrets.token_hex(3)}" if random.choice([True, True, False]) else None,
            "shift": random.choice(["Day", "Night", "On-call", "Rotating", "24-hour"]),
            "on_call": random.choice([True, True, False]),
            "jobs_completed": random.randint(20, 3000),
            "average_response_minutes": random.randint(15, 80),
            "on_time_rate_percent": round(random.uniform(80, 99), 1),
            "customer_rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 500),
            "incidents_count": random.randint(0, 2),
            "vehicle_damage_claims": random.randint(0, 2),
            "medical_exam_valid": random.choice([True, True, False]),
            "hire_date": (date.today() - timedelta(days=random.randint(30, 4000))).isoformat(),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog", "Hindi"], k=random.randint(1, 2)),
            "emergency_contact_name": self._person(),
            "emergency_contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "currency": "SAR",
            "status": status or random.choice(["available", "available", "on_job", "on_break", "off_duty", "on_leave", "inactive"]),
            "notes": random.choice(["", "Fast recovery expert", "Great with customers", "Heavy equipment certified", "Prefers night shift", "Can handle luxury cars"]),
        }

    @keyword("Generate Towing Request")
    def generate_towing_request(self, company=None, vehicle_make=None, vehicle_type=None, days_from_now=None, status=None):
        """Generates a customer towing request with vehicle, location, damage, service, pricing and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``vehicle_make`` (default ``None``): Optional vehicle make value; the default or a generated value is used when omitted.
        - ``vehicle_type`` (default ``None``): Optional vehicle type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``request_number``, ``company_id``, ``company_name``, ``customer_name``, ``customer_phone``, ``customer_email``, ``request_channel``, ``request_datetime``, ``service_type``, ``vehicle_type``, ``vehicle_make``, ``vehicle_model``, ``vehicle_year``, ``vehicle_color``, ``vehicle_plate``, ``vehicle_condition``, ``vehicle_operable``, ``vehicle_damage_notes``, ``passengers_in_vehicle``, ``pickup_location``, ``pickup_city``, ``pickup_latitude``, ``pickup_longitude``, ``dropoff_location``, ``dropoff_city``, ``distance_km``, ``requires_flatbed``, ``requires_winch``, ``requires_heavy_truck``, ``estimated_arrival_minutes``, ``base_hook_fee``, ``distance_fee``, ``after_hours_surcharge``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``insurance_case``, ``insurance_company``, ``police_report_number``, ``customer_waiver_signed``, ``photos_taken``, ``assigned_truck_id``, ``assigned_driver_id``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Towing Request |
        """
        company = company or self.generate_towing_company()
        city = random.choice(company.get("coverage_cities", self.CITIES))
        service_type = random.choice(company.get("services", self.SERVICE_TYPES))
        if service_type not in self.SERVICE_TYPES:
            service_type = "Flatbed Towing"
        vehicle_type = vehicle_type or random.choice(self.VEHICLE_TYPES)
        if vehicle_type not in self.VEHICLE_TYPES:
            vehicle_type = "Sedan"
        vehicle_make = vehicle_make or random.choice(self.VEHICLE_MAKES)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, -1, 0, 0, 0, 1, 2]))
        hour = random.randint(0, 23)
        distance = round(random.uniform(2, 120), 1)
        hook = float(company.get("base_hook_fee", 150))
        per_km = float(company.get("per_km_rate", 8))
        subtotal = round(hook + distance * per_km, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        pickup = f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Highway 40', 'Exit 12'])} , {city}"
        dropoff = random.choice([f"{random.choice(self.DISTRICTS)}, {city}", f"Workshop, {city}", f"{random.choice(self.CITIES)}", "Customer Home", "Authorized Dealer", "Impound Lot"])
        condition = random.choice(self.VEHICLE_CONDITIONS)
        return {
            "request_id": f"twrq_{secrets.token_hex(5)}",
            "request_number": f"TR-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "customer_name": self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "customer_email": f"customer_{secrets.token_hex(3)}@example.sa",
            "request_channel": random.choice(["Phone", "App", "WhatsApp", "Roadside Partner", "Insurance", "Walk-in", "Website"]),
            "request_datetime": self._iso(datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)),
            "service_type": service_type,
            "vehicle_type": vehicle_type,
            "vehicle_make": vehicle_make,
            "vehicle_model": random.choice(["Camry", "Corolla", "Elantra", "Sonata", "Patrol", "Land Cruiser", "Accord", "Yaris", "Tahoe", "X5"]),
            "vehicle_year": random.randint(2005, 2026),
            "vehicle_color": random.choice(["White", "Silver", "Grey", "Black", "Blue", "Red", "Brown"]),
            "vehicle_plate": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س'])}",
            "vehicle_condition": condition,
            "vehicle_operable": condition == "Operable" or random.choice([False, False]),
            "vehicle_damage_notes": random.choice(["", "Front bumper damage", "Flat front-left tire", "Battery dead", "Key locked inside", "Engine overheating", "Stuck in sandy shoulder", "No visible damage"]),
            "passengers_in_vehicle": random.randint(0, 4),
            "pickup_location": pickup,
            "pickup_city": city,
            "pickup_latitude": round(random.uniform(18.0, 31.0), 5),
            "pickup_longitude": round(random.uniform(35.0, 50.0), 5),
            "dropoff_location": dropoff,
            "dropoff_city": random.choice(self.CITIES),
            "distance_km": distance,
            "requires_flatbed": vehicle_type in ("Luxury Car", "Sports Car", "Bus") or random.choice([False, True]),
            "requires_winch": condition in ("Stuck in Sand", "Accident Damage", "Flood Damage") or random.choice([False, True]),
            "requires_heavy_truck": vehicle_type in ("Bus", "Heavy Truck", "Box Truck"),
            "estimated_arrival_minutes": random.randint(15, 90),
            "base_hook_fee": hook,
            "distance_fee": round(distance * per_km, 2),
            "after_hours_surcharge": round(subtotal * (int(company.get("after_hours_surcharge_percent", 25)) / 100.0), 2) if hour >= 22 or hour <= 5 else 0.0,
            "subtotal": subtotal,
            "discount": round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Cash", "Mada", "Credit Card", "Apple Pay", "Insurance", "Roadside Membership"]),
            "payment_status": random.choice(["paid", "paid", "pending", "unpaid", "insurance_billed"]),
            "insurance_case": random.choice([False, False, True]),
            "insurance_company": random.choice([None, None, "Tawuniya", "Bupa", "MedGulf", "Al Rajhi Insurance"]),
            "police_report_number": f"PR-{random.randint(100000, 999999)}" if condition == "Accident Damage" and random.choice([False, True]) else None,
            "customer_waiver_signed": random.choice([True, True, False]),
            "photos_taken": random.randint(0, 8),
            "assigned_truck_id": f"twtr_{secrets.token_hex(3)}" if random.choice([False, True]) else None,
            "assigned_driver_id": f"twdv_{secrets.token_hex(3)}" if random.choice([False, True]) else None,
            "status": status or random.choice(self.REQUEST_STATUSES),
            "notes": random.choice(["", "Customer waiting at pickup", "Low car - use flatbed", "Vehicle in underground parking", "No keys available", "Urgent - highway shoulder"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(0, 24))),
        }

    @keyword("Generate Towing Dispatch")
    def generate_towing_dispatch(self, request=None, truck=None, driver=None, status=None):
        """Generates a towing dispatch job with assignment, timestamps, response times, costs and status.

        Arguments:
        - ``request`` (default ``None``): Optional transfusion request dictionary used to link allocation/record fields.
        - ``truck`` (default ``None``): Optional truck value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``dispatch_id``, ``dispatch_number``, ``request_id``, ``request_number``, ``company_id``, ``company_name``, ``truck_id``, ``truck_code``, ``truck_class``, ``driver_id``, ``driver_name``, ``driver_phone``, ``customer_name``, ``customer_phone``, ``service_type``, ``pickup_location``, ``pickup_city``, ``dropoff_location``, ``distance_to_scene_km``, ``distance_towed_km``, ``assigned_at``, ``accepted_at``, ``en_route_at``, ``arrived_at``, ``loading_started_at``, ``loaded_at``, ``delivered_at``, ``response_time_minutes``, ``on_scene_time_minutes``, ``transport_time_minutes``, ``total_time_minutes``, ``eta_minutes``, ``eta_updated``, ``route_distance_km``, ``driver_notes``, ``customer_notified``, ``sms_sent``, ``call_recording``, ``dispatch_fee``, ``distance_fee``, ``waiting_fee``, ``extra_charges``, ``total_charge``, ``currency``, ``status``, ``exception``, ``notes``.

        Example:
        | ${result}= | Generate Towing Dispatch |
        """
        request = request or self.generate_towing_request()
        truck = truck or self.generate_tow_truck()
        driver = driver or self.generate_tow_truck_driver()
        assigned = self._now() - timedelta(minutes=random.randint(10, 120))
        en_route = assigned + timedelta(minutes=random.randint(1, 12))
        on_scene = en_route + timedelta(minutes=random.randint(10, 50))
        loaded = on_scene + timedelta(minutes=random.randint(5, 25))
        delivered = loaded + timedelta(minutes=random.randint(15, 80))
        return {
            "dispatch_id": f"twdp_{secrets.token_hex(5)}",
            "dispatch_number": f"DSP-{assigned.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "request_id": request.get("request_id"),
            "request_number": request.get("request_number"),
            "company_id": request.get("company_id"),
            "company_name": request.get("company_name"),
            "truck_id": truck.get("truck_id"),
            "truck_code": truck.get("truck_code"),
            "truck_class": truck.get("truck_class"),
            "driver_id": driver.get("driver_id"),
            "driver_name": driver.get("name"),
            "driver_phone": driver.get("phone"),
            "customer_name": request.get("customer_name"),
            "customer_phone": request.get("customer_phone"),
            "service_type": request.get("service_type"),
            "pickup_location": request.get("pickup_location"),
            "pickup_city": request.get("pickup_city"),
            "dropoff_location": request.get("dropoff_location"),
            "distance_to_scene_km": round(random.uniform(1, 35), 1),
            "distance_towed_km": float(request.get("distance_km", 10) or 10),
            "assigned_at": self._iso(assigned),
            "accepted_at": self._iso(assigned + timedelta(minutes=random.randint(0, 4))),
            "en_route_at": self._iso(en_route),
            "arrived_at": self._iso(on_scene),
            "loading_started_at": self._iso(on_scene + timedelta(minutes=random.randint(2, 12))),
            "loaded_at": self._iso(loaded),
            "delivered_at": self._iso(delivered),
            "response_time_minutes": int((on_scene - assigned).total_seconds() // 60),
            "on_scene_time_minutes": int((loaded - on_scene).total_seconds() // 60),
            "transport_time_minutes": int((delivered - loaded).total_seconds() // 60),
            "total_time_minutes": int((delivered - assigned).total_seconds() // 60),
            "eta_minutes": random.randint(10, 60),
            "eta_updated": random.choice([True, True, False]),
            "route_distance_km": round(random.uniform(2, 130), 1),
            "driver_notes": random.choice(["", "Flatbed requested", "Vehicle has low bumper", "Customer follow vehicle", "No keys at scene", "Winch needed for sandy shoulder"]),
            "customer_notified": random.choice([True, True, False]),
            "sms_sent": random.choice([True, True, False]),
            "call_recording": random.choice([False, False, True]),
            "dispatch_fee": round(float(request.get("base_hook_fee", 150)) * random.uniform(0.9, 1.1), 2),
            "distance_fee": float(request.get("distance_fee", 0) or 0),
            "waiting_fee": round(random.uniform(0, 120), 2) if random.choice([False, False, True]) else 0.0,
            "extra_charges": round(random.uniform(0, 200), 2) if random.choice([False, False, True]) else 0.0,
            "total_charge": float(request.get("total", 0) or 0),
            "currency": "SAR",
            "status": status or random.choice(self.DISPATCH_STATUSES),
            "exception": random.choice([None, None, None, "Customer not at location", "Vehicle locked", "Wrong address", "Truck breakdown"]),
            "notes": random.choice(["", "Smooth delivery", "Customer tipped", "Late arrival", "Delivered to dealer", "Damage documented before tow"]),
        }

    @keyword("Generate Roadside Assistance Call")
    def generate_roadside_assistance_call(self, company=None, driver=None, assistance_type=None, days_from_now=None, status=None):
        """Generates a roadside assistance call with incident, location, service time, pricing and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``assistance_type`` (default ``None``): Optional assistance type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``call_id``, ``call_number``, ``company_id``, ``company_name``, ``driver_id``, ``driver_name``, ``driver_phone``, ``customer_name``, ``customer_phone``, ``assistance_type``, ``incident_datetime``, ``location``, ``city``, ``latitude``, ``longitude``, ``hazard_lights_on``, ``vehicle_type``, ``vehicle_make``, ``vehicle_model``, ``vehicle_year``, ``vehicle_plate``, ``vehicle_color``, ``battery_voltage``, ``tire_pressure_before_psi``, ``fuel_liters_delivered``, ``response_arrival_minutes``, ``service_duration_minutes``, ``total_duration_minutes``, ``base_fee``, ``callout_fee``, ``parts_cost``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``roadside_member``, ``customer_signature``, ``photos_count``, ``safety_advice_given``, ``follow_up_required``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roadside Assistance Call |
        """
        company = company or self.generate_towing_company()
        driver = driver or self.generate_tow_truck_driver(company)
        assistance_type = assistance_type or random.choice(self.ROADSIDE_TYPES)
        if assistance_type not in self.ROADSIDE_TYPES:
            assistance_type = "Jump Start"
        city = random.choice(company.get("coverage_cities", self.CITIES))
        incident = self._now() - timedelta(minutes=random.randint(15, 360))
        arrived = incident + timedelta(minutes=random.randint(15, 60))
        completed = arrived + timedelta(minutes=random.randint(10, 45))
        base_fee = {"Jump Start": 80, "Flat Tire Change": 90, "Fuel Delivery": 120, "Lockout Service": 100, "Battery Replacement": 350, "Tire Inflation": 50, "Coolant Top-Up": 70, "Winch-Out": 250, "Vehicle Recovery": 400}.get(assistance_type, 100)
        fee = round(base_fee * random.uniform(0.9, 1.2), 2)
        vat = round(fee * 0.15, 2)
        total = round(fee + vat, 2)
        return {
            "call_id": f"twrs_{secrets.token_hex(5)}",
            "call_number": f"RSA-{incident.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "driver_id": driver.get("driver_id"),
            "driver_name": driver.get("name"),
            "driver_phone": driver.get("phone"),
            "customer_name": self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "assistance_type": assistance_type,
            "incident_datetime": self._iso(incident),
            "location": random.choice([f"{random.choice(self.HIGHWAYS)} , {city}", f"{random.choice(self.DISTRICTS)} , {city}", "Parking garage", "Fuel station forecourt", "Home driveway", "Shopping mall parking"]),
            "city": city,
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "hazard_lights_on": random.choice([True, True, False]),
            "vehicle_type": random.choice(self.VEHICLE_TYPES),
            "vehicle_make": random.choice(self.VEHICLE_MAKES),
            "vehicle_model": random.choice(["Camry", "Corolla", "Elantra", "Patrol", "Accord", "Tahoe", "Sportage"]),
            "vehicle_year": random.randint(2008, 2026),
            "vehicle_plate": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س'])}",
            "vehicle_color": random.choice(["White", "Silver", "Grey", "Black", "Blue", "Red"]),
            "battery_voltage": round(random.uniform(9.5, 12.6), 1) if assistance_type in ("Jump Start", "Battery Replacement") else None,
            "tire_pressure_before_psi": random.randint(10, 30) if assistance_type in ("Flat Tire Change", "Tire Inflation") else None,
            "fuel_liters_delivered": random.choice([5, 10, 20]) if assistance_type == "Fuel Delivery" else None,
            "response_arrival_minutes": int((arrived - incident).total_seconds() // 60),
            "service_duration_minutes": int((completed - arrived).total_seconds() // 60),
            "total_duration_minutes": int((completed - incident).total_seconds() // 60),
            "base_fee": fee,
            "callout_fee": round(random.uniform(0, 80), 2) if random.choice([False, False, True]) else 0.0,
            "parts_cost": round(random.uniform(200, 650), 2) if assistance_type == "Battery Replacement" else 0.0,
            "discount": round(fee * random.choice([0.0, 0.0, 0.1]), 2),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Cash", "Mada", "Credit Card", "Apple Pay", "Roadside Membership", "Insurance"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "membership_billed"]),
            "roadside_member": random.choice([False, False, True]),
            "customer_signature": random.choice([True, True, False]),
            "photos_count": random.randint(0, 6),
            "safety_advice_given": random.choice([True, True, False]),
            "follow_up_required": random.choice([False, False, False, True]),
            "status": status or random.choice(["received", "assigned", "en_route", "on_scene", "completed", "completed", "completed", "cancelled", "failed"]),
            "notes": random.choice(["", "Driver jump-started battery", "Spare tire installed", "Customer advised to replace battery", "Fuel delivered", "Key opened by locksmith"]),
        }

    @keyword("Generate Vehicle Impound Record")
    def generate_vehicle_impound_record(self, company=None, request=None, status=None):
        """Generates an impounded vehicle record with reason, lot location, fees, release and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``request`` (default ``None``): Optional transfusion request dictionary used to link allocation/record fields.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``impound_id``, ``impound_number``, ``company_id``, ``company_name``, ``city``, ``lot_location``, ``lot_spot``, ``request_id``, ``request_number``, ``owner_name``, ``owner_phone``, ``driver_name``, ``vehicle_type``, ``vehicle_make``, ``vehicle_model``, ``vehicle_year``, ``vehicle_plate``, ``vehicle_color``, ``vin``, ``impound_date``, ``impound_time``, ``impounded_at``, ``impound_reason``, ``authority``, ``authority_reference``, ``vehicle_condition``, ``inventory_items``, ``inventory_photos``, ``keys_secured``, ``vehicle_damage_notes``, ``towing_fee``, ``storage_days``, ``storage_fee_per_day``, ``storage_fee``, ``release_admin_fee``, ``subtotal``, ``vat``, ``total_due``, ``currency``, ``released``, ``released_to``, ``released_at``, ``release_id_verified``, ``release_payment_status``, ``police_hold``, ``lien_notice_sent``, ``auction_eligible_after_days``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Vehicle Impound Record |
        """
        company = company or self.generate_towing_company()
        request = request or self.generate_towing_request(company=company)
        impounded_at = self._now() - timedelta(hours=random.randint(2, 240))
        fees = round(random.uniform(80, 500), 2)
        storage_per_day = float(company.get("storage_fee_per_day", 75))
        days = random.randint(0, 14)
        storage = round(storage_per_day * days, 2)
        subtotal = round(fees + storage, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        released = random.choice([False, False, False, True])
        return {
            "impound_id": f"twim_{secrets.token_hex(5)}",
            "impound_number": f"IMP-{impounded_at.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "city": company.get("city"),
            "lot_location": random.choice(["Main Impound Yard", "North Yard", "Airport Lot", "Branch Lot", "Secure Lot"]),
            "lot_spot": f"Z-{random.randint(1, 20):02d}-{random.randint(1, 60):02d}",
            "request_id": request.get("request_id"),
            "request_number": request.get("request_number"),
            "owner_name": self._person(),
            "owner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "driver_name": self._person(),
            "vehicle_type": request.get("vehicle_type"),
            "vehicle_make": request.get("vehicle_make"),
            "vehicle_model": request.get("vehicle_model"),
            "vehicle_year": request.get("vehicle_year"),
            "vehicle_plate": request.get("vehicle_plate"),
            "vehicle_color": request.get("vehicle_color"),
            "vin": f"JT{random.randint(100000000000000, 999999999999999)}",
            "impound_date": impounded_at.date().isoformat(),
            "impound_time": impounded_at.strftime("%H:%M"),
            "impounded_at": self._iso(impounded_at),
            "impound_reason": random.choice(["Parking Violation", "Traffic Violation", "Accident Investigation", "Abandoned Vehicle", "No Registration", "Expired Insurance", "Recovery from Private Property", "Unlicensed Driver", "Police Request"]),
            "authority": random.choice(["Traffic Police", "Municipality", "Private Property", "Insurance Company", "Towing Company", "Court Order"]),
            "authority_reference": f"AUTH-{random.randint(100000, 999999)}",
            "vehicle_condition": random.choice(self.VEHICLE_CONDITIONS),
            "inventory_items": random.sample(["Spare tire", "Jack", "Fire extinguisher", "Phone charger", "Child seat", "Umbrella", "Shopping bags", "Laptop bag", "Sunglasses", "Coins", "Tools", "None"], k=random.randint(1, 4)),
            "inventory_photos": random.randint(1, 12),
            "keys_secured": random.choice([True, True, False]),
            "vehicle_damage_notes": random.choice(["", "Scratch on rear bumper", "Cracked windshield", "Dent on left door", "No visible damage"]),
            "towing_fee": fees,
            "storage_days": days,
            "storage_fee_per_day": storage_per_day,
            "storage_fee": storage,
            "release_admin_fee": round(random.uniform(0, 150), 2),
            "subtotal": subtotal,
            "vat": vat,
            "total_due": total,
            "currency": "SAR",
            "released": released,
            "released_to": self._person() if released else None,
            "released_at": self._iso(impounded_at + timedelta(hours=random.randint(2, 120))) if released else None,
            "release_id_verified": random.choice([True, True, False]) if released else None,
            "release_payment_status": random.choice(["paid", "paid", "waived", "pending"]) if released else None,
            "police_hold": random.choice([False, False, False, True]),
            "lien_notice_sent": random.choice([False, False, True]),
            "auction_eligible_after_days": random.choice([30, 60, 90]),
            "status": status or ("released" if released else random.choice(["impounded", "impounded", "in_lot", "in_lot", "pending_release", "police_hold", "auction_eligible"])),
            "notes": random.choice(["", "Owner contacted", "Awaiting police clearance", "Payment plan requested", "Inventory complete", "Vehicle moved to covered lot"]),
        }

    @keyword("Generate Towing Invoice")
    def generate_towing_invoice(self, company=None, request=None, dispatch=None, discount_percent=None, status=None):
        """Generates a towing invoice with hook, distance, waiting, extras, VAT, payment and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``request`` (default ``None``): Optional transfusion request dictionary used to link allocation/record fields.
        - ``dispatch`` (default ``None``): Optional dispatch value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``city``, ``request_id``, ``request_number``, ``dispatch_id``, ``dispatch_number``, ``customer_name``, ``customer_phone``, ``billing_address``, ``vehicle_plate``, ``invoice_date``, ``due_date``, ``service_date``, ``lines``, ``lines_count``, ``distance_km``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``insurance_claim_number``, ``insurance_covered_amount``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Towing Invoice |
        """
        company = company or self.generate_towing_company()
        request = request or self.generate_towing_request(company=company)
        dispatch = dispatch or self.generate_towing_dispatch(request=request)
        lines = [
            {"description": f"{request.get('service_type', 'Towing')} - hook/base fee", "quantity": 1, "unit_price": float(request.get("base_hook_fee", 150)), "line_total": round(float(request.get("base_hook_fee", 150)), 2)},
            {"description": f"Distance {request.get('distance_km', 0)} km", "quantity": 1, "unit_price": float(request.get("distance_fee", 0)), "line_total": round(float(request.get("distance_fee", 0)), 2)},
        ]
        after_hours = float(request.get("after_hours_surcharge", 0) or 0)
        if after_hours > 0:
            lines.append({"description": "After-hours surcharge", "quantity": 1, "unit_price": after_hours, "line_total": round(after_hours, 2)})
        waiting = float(dispatch.get("waiting_fee", 0) or 0)
        if waiting > 0:
            lines.append({"description": "Waiting time fee", "quantity": 1, "unit_price": waiting, "line_total": round(waiting, 2)})
        extras = float(dispatch.get("extra_charges", 0) or 0)
        if extras > 0:
            lines.append({"description": "Extra equipment / recovery charge", "quantity": 1, "unit_price": extras, "line_total": round(extras, 2)})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"twinv_{secrets.token_hex(5)}",
            "invoice_number": f"TWI-{today.year}-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "city": company.get("city"),
            "request_id": request.get("request_id"),
            "request_number": request.get("request_number"),
            "dispatch_id": dispatch.get("dispatch_id"),
            "dispatch_number": dispatch.get("dispatch_number"),
            "customer_name": request.get("customer_name"),
            "customer_phone": request.get("customer_phone"),
            "billing_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {company.get('city')}",
            "vehicle_plate": request.get("vehicle_plate"),
            "invoice_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 15, 30]))).isoformat(),
            "service_date": str(request.get("request_datetime", today.isoformat()))[:10],
            "lines": lines,
            "lines_count": len(lines),
            "distance_km": request.get("distance_km", 0),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Cash", "Mada", "Credit Card", "Apple Pay", "Insurance", "Roadside Membership"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "insurance_pending", "overdue"]),
            "insurance_claim_number": f"CLM-{random.randint(100000, 999999)}" if request.get("insurance_case") else None,
            "insurance_covered_amount": round(total * random.uniform(0.6, 1.0), 2) if request.get("insurance_case") else 0.0,
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Thank you for choosing us", "Insurance billing pending", "Card payment received", "Discount applied", "Distance includes return trip"]),
        }
