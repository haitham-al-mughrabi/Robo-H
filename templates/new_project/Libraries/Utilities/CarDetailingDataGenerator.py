import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CarDetailingDataGenerator:
    """
    Robot Framework library for car-detailing test data: detailing studios,
    detailers, vehicles, packages, appointments, detailing records, memberships
    and invoices.

    Examples:
    | ${studio}= | Generate Car Detailing Studio | city=Riyadh |
    | ${vehicle}= | Generate Detailing Vehicle | vehicle_type=SUV |
    | ${appointment}= | Generate Car Detailing Appointment | studio=${studio} | vehicle=${vehicle} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICES = ["Exterior Wash", "Hand Wash", "Interior Vacuum", "Interior Deep Clean", "Leather Conditioning", "Clay Bar Treatment", "Machine Polish", "Paint Correction", "Ceramic Coating", "Wax & Sealant", "Headlight Restoration", "Engine Bay Cleaning", "Tire Dressing", "Glass Coating", "Odor Removal", "Shampoo Carpets", "Dashboard Conditioning", "Trim Restoration", "Convertible Top Care", "Wheel Deep Clean"]
    PACKAGES = ["Express Wash", "Interior Refresh", "Full Detailing", "Premium Detail", "Ceramic Package", "Paint Correction Package", "Showroom Shine", "SUV Full Detail", "Maintenance Detail", "New Car Protection", "Pre-Sale Detail"]
    VEHICLE_TYPES = ["Sedan", "SUV", "Pickup", "Hatchback", "Coupe", "Convertible", "Luxury Car", "Sports Car", "Van", "Off-Road Vehicle", "Classic Car", "Electric Vehicle", "Motorcycle"]
    PAINT_CONDITIONS = ["Excellent", "Good", "Swirled", "Oxidized", "Dull", "Heavily Scratched", "Water Spots", "Matte", "Freshly Painted"]
    INTERIOR_CONDITIONS = ["Excellent", "Good", "Dusty", "Stained", "Pet Hair", "Smoke Odor", "Muddy", "Heavily Soiled"]
    APPOINTMENT_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "in_service", "quality_check", "ready_for_pickup", "completed", "completed", "completed", "cancelled", "no_show", "rescheduled"]
    MEMBERSHIP_TIERS = ["Basic", "Silver", "Gold", "Platinum", "Fleet", "Ceramic Care"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "Cash", "Credit Card", "Bank Transfer", "Tabby Installments"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    STUDIO_NAMES = ["Mirror Finish Detailing", "Auto Glow Studio", "Prestige Car Care", "The Detailing Lab", "Shine & Protect", "Luxury Auto Spa", "Crystal Coat Detailing", "Prime Detail Studio"]
    VEHICLE_MAKES = ["Toyota", "Hyundai", "Nissan", "Honda", "Mercedes-Benz", "BMW", "Audi", "Lexus", "Porsche", "Ford", "Chevrolet", "Land Rover", "Tesla", "Genesis"]
    VEHICLE_MODELS = ["Camry", "Corolla", "Land Cruiser", "Patrol", "Civic", "Accord", "Elantra", "Tucson", "S-Class", "5 Series", "Q7", "RX 350", "Cayenne", "Range Rover", "Model Y"]
    COLORS = ["White", "Pearl White", "Silver", "Grey", "Black", "Blue", "Red", "Green", "Bronze", "Champagne", "Matte Black", "Midnight Blue"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CarDetailingDataGenerator.FIRST_NAMES)} {random.choice(CarDetailingDataGenerator.LAST_NAMES)}"

    @keyword("Get Car Detailing Services")
    def get_car_detailing_services(self):
        """Returns supported car detailing services.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Car Detailing Services |
        """
        return list(self.SERVICES)

    @keyword("Get Car Detailing Packages")
    def get_car_detailing_packages(self):
        """Returns supported car detailing package names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Car Detailing Packages |
        """
        return list(self.PACKAGES)

    @keyword("Generate Car Detailing Studio")
    def generate_car_detailing_studio(self, name=None, city=None, status=None):
        """Generates a car detailing studio with bays, services, packages, equipment, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``studio_id``, ``studio_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``instagram_handle``, ``opened_year``, ``area_sqm``, ``detailing_bays``, ``wash_bays``, ``air_conditioned_bay``, ``inspection_lights``, ``paint_correction_booth``, ``ceramic_cure_room``, ``water_filtration``, ``steam_cleaners``, ``extraction_machines``, ``polishers_count``, ``detailers_count``, ``services``, ``packages``, ``express_wash_price``, ``full_detail_price_sedan``, ``full_detail_price_suv``, ``ceramic_coating_price``, ``paint_correction_price``, ``interior_detail_price``, ``average_ticket``, ``currency``, ``ceramic_brands``, ``uses_waterless_wash``, ``mobile_detailing``, ``pickup_dropoff``, ``fleet_services``, ``motorcycle_detailing``, ``online_booking``, ``waiting_lounge``, ``cafe``, ``wifi``, ``membership_available``, ``gift_vouchers``, ``card_payment``, ``opening_hours``, ``parking_spaces``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Car Detailing Studio |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.STUDIO_NAMES)} {city}"
        bays = random.randint(1, 14)
        return {
            "studio_id": f"cdst_{secrets.token_hex(4)}",
            "studio_code": f"CD-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@detailing.example.sa",
            "website": f"https://www.detailing_{secrets.token_hex(2)}.example.sa",
            "instagram_handle": f"@detail_{city.lower()}_{random.randint(10, 99)}",
            "opened_year": random.randint(2012, 2024),
            "area_sqm": round(random.uniform(120, 1600), 1),
            "detailing_bays": bays,
            "wash_bays": random.randint(1, max(2, bays)),
            "air_conditioned_bay": random.choice([True, True, False]),
            "inspection_lights": random.choice([True, True, True, False]),
            "paint_correction_booth": random.choice([False, False, True]),
            "ceramic_cure_room": random.choice([False, False, True]),
            "water_filtration": random.choice([True, True, False]),
            "steam_cleaners": random.randint(1, 4),
            "extraction_machines": random.randint(1, 4),
            "polishers_count": random.randint(2, 8),
            "detailers_count": random.randint(2, 20),
            "services": random.sample(self.SERVICES, k=random.randint(12, 18)),
            "packages": random.sample(self.PACKAGES, k=random.randint(5, 9)),
            "express_wash_price": round(random.uniform(50, 120), 2),
            "full_detail_price_sedan": round(random.uniform(350, 900), 2),
            "full_detail_price_suv": round(random.uniform(450, 1200), 2),
            "ceramic_coating_price": round(random.uniform(1500, 6000), 2),
            "paint_correction_price": round(random.uniform(900, 3500), 2),
            "interior_detail_price": round(random.uniform(200, 650), 2),
            "average_ticket": round(random.uniform(250, 1500), 2),
            "currency": "SAR",
            "ceramic_brands": random.sample(["Gtechniq", "Gyeon", "CarPro", "XPEL", "Ceramic Pro", "3M", "Menzerna", "Sonax"], k=random.randint(2, 5)),
            "uses_waterless_wash": random.choice([False, False, True]),
            "mobile_detailing": random.choice([False, False, True]),
            "pickup_dropoff": random.choice([True, True, False]),
            "fleet_services": random.choice([True, False]),
            "motorcycle_detailing": random.choice([True, False]),
            "online_booking": random.choice([True, True, False]),
            "waiting_lounge": random.choice([True, True, False]),
            "cafe": random.choice([False, False, True]),
            "wifi": random.choice([True, True, False]),
            "membership_available": random.choice([True, True, False]),
            "gift_vouchers": random.choice([True, True, False]),
            "card_payment": random.choice([True, True, False]),
            "opening_hours": random.choice(["08:00-22:00", "09:00-23:00", "09:00-21:00", "10:00-22:00", "08:00-20:00"]),
            "parking_spaces": random.randint(2, 60),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "reviews_count": random.randint(10, 3000),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Ceramic coating specialists", "Paint correction experts", "Mobile service available", "Luxury car experience", "Fleet packages", "Showroom finish"]),
        }

    @keyword("Generate Car Detailer")
    def generate_car_detailer(self, studio=None, name=None, specialty=None, status=None):
        """Generates a car detailer with specialties, certifications, equipment skills, schedule and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``detailer_id``, ``detailer_code``, ``name``, ``gender``, ``age``, ``studio_id``, ``studio_name``, ``city``, ``phone``, ``email``, ``specialty``, ``specialties``, ``experience_years``, ``certifications``, ``polishing_skill``, ``paint_correction_skill``, ``ceramic_coating_skill``, ``interior_skill``, ``languages``, ``bay_number``, ``employment_type``, ``commission_percent``, ``hourly_rate``, ``cars_per_day``, ``cars_per_month``, ``cars_total``, ``average_detail_minutes``, ``repeat_client_percent``, ``customer_rating``, ``reviews_count``, ``own_tools``, ``work_days``, ``shift``, ``before_after_photos_mandatory``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Car Detailer |
        """
        studio = studio or self.generate_car_detailing_studio()
        name = name or self._person()
        specialty = specialty or random.choice(["Paint Correction", "Ceramic Coating", "Interior Detailing", "Exterior Polishing", "Leather Care", "Odor Removal", "Headlight Restoration", "Fleet Detailing"])
        return {
            "detailer_id": f"cddt_{secrets.token_hex(4)}",
            "detailer_code": f"DT-{random.randint(100, 999)}",
            "name": name,
            "gender": random.choice(["male", "male", "male", "female"]),
            "age": random.randint(19, 55),
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "city": studio.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"detailer_{secrets.token_hex(3)}@detailing.example.sa",
            "specialty": specialty,
            "specialties": list(dict.fromkeys([specialty] + random.sample(["Paint Correction", "Ceramic Coating", "Interior Detailing", "Exterior Polishing", "Leather Care", "Odor Removal", "Headlight Restoration", "Fleet Detailing", "Motorcycle Detailing"], k=random.randint(2, 4)))),
            "experience_years": random.randint(1, 20),
            "certifications": random.sample(["Gtechniq Accredited", "Gyeon Certified", "XPEL PPF", "Ceramic Pro Installer", "IDA Certified Detailer", "3M Preferred", "Auto Detailing Diploma", "First Aid"], k=random.randint(2, 5)),
            "polishing_skill": random.choice(["intermediate", "advanced", "advanced", "expert"]),
            "paint_correction_skill": random.choice(["basic", "intermediate", "advanced", "expert"]),
            "ceramic_coating_skill": random.choice(["basic", "intermediate", "advanced", "expert"]),
            "interior_skill": random.choice(["intermediate", "advanced", "expert"]),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi", "Tagalog", "Nepali"], k=random.randint(1, 2)),
            "bay_number": random.randint(1, max(1, int(studio.get("detailing_bays", 4) or 4))),
            "employment_type": random.choice(["Full-time", "Part-time", "Commission", "Contractor"]),
            "commission_percent": random.choice([15, 20, 25, 30, 35]),
            "hourly_rate": round(random.uniform(40, 180), 2),
            "cars_per_day": random.randint(1, 8),
            "cars_per_month": random.randint(15, 180),
            "cars_total": random.randint(50, 4000),
            "average_detail_minutes": random.randint(60, 480),
            "repeat_client_percent": round(random.uniform(40, 90), 1),
            "customer_rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 700),
            "own_tools": random.choice([True, True, False]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "shift": random.choice(["Morning", "Evening", "Full Day", "Split"]),
            "before_after_photos_mandatory": random.choice([True, True, False]),
            "status": status or random.choice(["active", "active", "active", "active", "busy", "on_leave", "inactive"]),
            "notes": random.choice(["", "Paint correction expert", "Ceramic certified", "Great with interiors", "Fast express details", "Luxury car specialist"]),
        }

    @keyword("Generate Detailing Vehicle")
    def generate_detailing_vehicle(self, owner_name=None, vehicle_type=None, status=None):
        """Generates a detailing vehicle with make, model, paint/interior condition, history and status.

        Arguments:
        - ``owner_name`` (default ``None``): Optional owner name override.
        - ``vehicle_type`` (default ``None``): Optional vehicle type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``vehicle_id``, ``vehicle_code``, ``vehicle_type``, ``make``, ``model``, ``year``, ``color``, ``color_type``, ``plate_number``, ``vin``, ``license_owner_name``, ``owner_phone``, ``owner_email``, ``odometer_km``, ``paint_condition``, ``interior_condition``, ``paint_protection``, ``last_detailed_date``, ``last_detail_type``, ``last_detail_shop``, ``exterior_damage``, ``interior_issues``, ``water_spots``, ``swirl_marks``, ``leather_seats``, ``sunroof``, ``third_row_seats``, ``carpet_color``, ``seat_material``, ``has_pet_hair``, ``smoke_odor``, ``mold_odor``, ``ceramic_coating_expiry``, ``photos_count``, ``photo_url``, ``insurance_claim``, ``special_instructions``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Detailing Vehicle |
        """
        owner_name = owner_name or self._person()
        vehicle_type = vehicle_type or random.choice(self.VEHICLE_TYPES)
        if vehicle_type not in self.VEHICLE_TYPES:
            vehicle_type = "Sedan"
        make = random.choice(self.VEHICLE_MAKES)
        model = random.choice(self.VEHICLE_MODELS)
        year = random.randint(2008, 2026)
        return {
            "vehicle_id": f"cdve_{secrets.token_hex(4)}",
            "vehicle_code": f"VEH-{random.randint(100000, 999999)}",
            "vehicle_type": vehicle_type,
            "make": make,
            "model": model,
            "year": year,
            "color": random.choice(self.COLORS),
            "color_type": random.choice(["Solid", "Metallic", "Pearl", "Matte", "Satin"]),
            "plate_number": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س'])}",
            "vin": f"JT{random.randint(100000000000000, 999999999999999)}",
            "license_owner_name": owner_name,
            "owner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "owner_email": f"owner_{secrets.token_hex(3)}@example.sa",
            "odometer_km": random.randint(1000, 350000),
            "paint_condition": random.choice(self.PAINT_CONDITIONS),
            "interior_condition": random.choice(self.INTERIOR_CONDITIONS),
            "paint_protection": random.choice(["None", "Wax", "Sealant", "Ceramic Coating", "Paint Protection Film", "Vinyl Wrap"]),
            "last_detailed_date": (date.today() - timedelta(days=random.randint(7, 500))).isoformat(),
            "last_detail_type": random.choice(self.PACKAGES),
            "last_detail_shop": random.choice(["Previous Shop", "Dealer", "Self", "Mobile Detailer", "None"]),
            "exterior_damage": random.sample(["None", "None", "Rear bumper scratch", "Hood stone chips", "Door ding", "Curb rash on wheel", "Cracked windshield", "Faded roof"], k=random.randint(1, 2)),
            "interior_issues": random.sample(["None", "None", "Dusty dashboard", "Coffee stain", "Pet hair", "Odor", "Worn steering wheel", "Scratched trim"], k=random.randint(1, 2)),
            "water_spots": random.choice([False, False, True]),
            "swirl_marks": random.choice([False, False, True]),
            "leather_seats": random.choice([True, True, False]),
            "sunroof": random.choice([True, False]),
            "third_row_seats": vehicle_type in ("SUV", "Van") or random.choice([False, True]),
            "carpet_color": random.choice(["Black", "Beige", "Grey", "Brown", "Cream"]),
            "seat_material": random.choice(["Leather", "Fabric", "Leatherette", "Alcantara", "Vinyl"]),
            "has_pet_hair": random.choice([False, False, False, True]),
            "smoke_odor": random.choice([False, False, False, True]),
            "mold_odor": random.choice([False, False, False, True]),
            "ceramic_coating_expiry": (date.today() + timedelta(days=random.randint(30, 1500))).isoformat() if random.choice([False, True]) else None,
            "photos_count": random.randint(0, 12),
            "photo_url": f"https://cdn.detailing.example.sa/vehicles/{secrets.token_hex(4)}.jpg",
            "insurance_claim": random.choice([False, False, False, True]),
            "special_instructions": random.choice(["", "Owner is very particular about swirls", "Do not use rotary polisher", "Remove child seat before vacuum", "Keep trunk untouched", "Fragrance-free products only", "Owner waiting"]),
            "status": status or random.choice(["active", "active", "active", "new", "vip", "fleet", "inactive"]),
            "notes": random.choice(["", "Show car", "Regular maintenance customer", "Luxury vehicle", "Family SUV", "Off-road use", "First time customer"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 600))),
        }

    @keyword("Generate Car Detailing Package")
    def generate_car_detailing_package(self, studio=None, package_name=None, vehicle_type=None, status=None):
        """Generates a car detailing package with included services, duration, pricing by vehicle size and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``package_name`` (default ``None``): Optional package name override; a realistic value is chosen when omitted.
        - ``vehicle_type`` (default ``None``): Optional vehicle type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``package_id``, ``package_code``, ``name``, ``studio_id``, ``studio_name``, ``city``, ``vehicle_type``, ``description``, ``included_services``, ``services_count``, ``base_price``, ``sedan_price``, ``suv_price``, ``truck_price``, ``luxury_car_surcharge_percent``, ``extra_large_surcharge``, ``heavily_soiled_surcharge``, ``pet_hair_surcharge``, ``exterior_hand_wash``, ``interior_detail``, ``paint_correction``, ``ceramic_coating``, ``wax_sealant``, ``clay_bar``, ``engine_bay_cleaning``, ``odor_removal``, ``duration_hours``, ``curing_hours``, ``requires_drop_off``, ``warranty_months``, ``maintenance_required``, ``maintenance_interval_months``, ``currency``, ``popular``, ``active``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Car Detailing Package |
        """
        studio = studio or self.generate_car_detailing_studio()
        package_name = package_name or random.choice(self.PACKAGES)
        if package_name not in self.PACKAGES:
            package_name = "Full Detailing"
        vehicle_type = vehicle_type or random.choice(self.VEHICLE_TYPES)
        services_map = {
            "Express Wash": ["Exterior Wash", "Hand Wash", "Tire Dressing"],
            "Interior Refresh": ["Interior Vacuum", "Dashboard Conditioning", "Interior Deep Clean"],
            "Full Detailing": ["Exterior Wash", "Hand Wash", "Interior Vacuum", "Interior Deep Clean", "Clay Bar Treatment", "Wax & Sealant", "Tire Dressing", "Glass Coating"],
            "Premium Detail": ["Hand Wash", "Clay Bar Treatment", "Machine Polish", "Interior Deep Clean", "Leather Conditioning", "Engine Bay Cleaning", "Headlight Restoration", "Glass Coating"],
            "Ceramic Package": ["Hand Wash", "Clay Bar Treatment", "Paint Correction", "Ceramic Coating", "Leather Conditioning", "Tire Dressing", "Glass Coating"],
            "Paint Correction Package": ["Hand Wash", "Clay Bar Treatment", "Paint Correction", "Machine Polish", "Wax & Sealant", "Headlight Restoration"],
            "Showroom Shine": ["Hand Wash", "Clay Bar Treatment", "Machine Polish", "Wax & Sealant", "Interior Vacuum", "Tire Dressing", "Glass Coating"],
            "SUV Full Detail": ["Exterior Wash", "Hand Wash", "Interior Vacuum", "Interior Deep Clean", "Shampoo Carpets", "Wax & Sealant", "Tire Dressing"],
            "Maintenance Detail": ["Hand Wash", "Wax & Sealant", "Interior Vacuum", "Tire Dressing", "Glass Coating"],
            "New Car Protection": ["Hand Wash", "Clay Bar Treatment", "Ceramic Coating", "Glass Coating", "Wax & Sealant"],
            "Pre-Sale Detail": ["Exterior Wash", "Hand Wash", "Interior Deep Clean", "Machine Polish", "Engine Bay Cleaning", "Headlight Restoration"],
        }
        services = services_map.get(package_name, ["Hand Wash", "Interior Vacuum", "Wax & Sealant"])
        base = random.uniform(300, 2800) if package_name not in ("Express Wash", "Maintenance Detail") else random.uniform(70, 280)
        price = round(base * random.uniform(0.95, 1.15), 2)
        return {
            "package_id": f"cdpk_{secrets.token_hex(4)}",
            "package_code": f"PKG-{random.randint(100, 999)}",
            "name": package_name,
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "city": studio.get("city"),
            "vehicle_type": vehicle_type,
            "description": f"{package_name} package designed for {vehicle_type.lower()} vehicles.",
            "included_services": services,
            "services_count": len(services),
            "base_price": price,
            "sedan_price": round(price, 2),
            "suv_price": round(price * random.uniform(1.15, 1.35), 2),
            "truck_price": round(price * random.uniform(1.2, 1.45), 2),
            "luxury_car_surcharge_percent": random.choice([0, 10, 15, 20]),
            "extra_large_surcharge": round(random.uniform(0, 300), 2),
            "heavily_soiled_surcharge": round(random.uniform(50, 300), 2),
            "pet_hair_surcharge": round(random.uniform(30, 150), 2),
            "exterior_hand_wash": any("Wash" in s or "hand" in s.lower() for s in services),
            "interior_detail": any("Interior" in s for s in services),
            "paint_correction": "Paint Correction" in services,
            "ceramic_coating": "Ceramic Coating" in services,
            "wax_sealant": "Wax & Sealant" in services,
            "clay_bar": "Clay Bar Treatment" in services,
            "engine_bay_cleaning": "Engine Bay Cleaning" in services,
            "odor_removal": "Odor Removal" in services,
            "duration_hours": random.choice([1, 2, 3, 4, 5, 6, 8, 12]),
            "curing_hours": random.choice([0, 0, 24, 48]) if "Ceramic Coating" in services else 0,
            "requires_drop_off": random.choice([True, True, False]),
            "warranty_months": random.choice([0, 3, 6, 12, 24, 60]) if "Ceramic" in package_name or "Paint" in package_name else 0,
            "maintenance_required": random.choice([False, False, True]),
            "maintenance_interval_months": random.choice([0, 3, 6, 12]),
            "currency": "SAR",
            "popular": random.choice([False, False, True]),
            "active": random.choice([True, True, True, False]),
            "status": status or random.choice(["active", "active", "active", "active", "seasonal", "hidden", "retired"]),
            "notes": random.choice(["", "Most popular", "Best for new cars", "Long-lasting protection", "Great before selling", "Recommended every 6 months"]),
        }

    @keyword("Generate Car Detailing Appointment")
    def generate_car_detailing_appointment(self, studio=None, vehicle=None, detailer=None, package_name=None, days_from_now=None, status=None):
        """Generates a car detailing appointment with schedule, package, services, pricing, payment and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``detailer`` (default ``None``): Optional detailer value; the default or a generated value is used when omitted.
        - ``package_name`` (default ``None``): Optional package name override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``booking_reference``, ``studio_id``, ``studio_name``, ``city``, ``vehicle_id``, ``vehicle_make``, ``vehicle_model``, ``vehicle_year``, ``vehicle_type``, ``vehicle_plate``, ``vehicle_color``, ``owner_name``, ``owner_phone``, ``detailer_id``, ``detailer_name``, ``bay_number``, ``package_name``, ``services``, ``service_date``, ``drop_off_time``, ``start_at``, ``estimated_completion_at``, ``duration_minutes``, ``estimated_duration_hours``, ``paint_condition_on_arrival``, ``interior_condition_on_arrival``, ``odometer_in_km``, ``odometer_out_km``, ``fuel_level_percent``, ``existing_damage_notes``, ``walk_around_photos``, ``valuables_removed``, ``keys_checkin``, ``base_price``, ``surcharge``, ``addons``, ``addons_total``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_paid``, ``booking_channel``, ``complimentary_pickup``, ``customer_waiting``, ``loaner_car``, ``checked_in``, ``quality_check_passed``, ``customer_rating``, ``tip_amount``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Car Detailing Appointment |
        """
        studio = studio or self.generate_car_detailing_studio()
        vehicle = vehicle or self.generate_detailing_vehicle()
        detailer = detailer or self.generate_car_detailer(studio)
        package = self.generate_car_detailing_package(studio, package_name=package_name, vehicle_type=vehicle.get("vehicle_type"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-7, -2, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(8, 17)
        duration = int(package.get("duration_hours", 2)) * 60
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        base = float(package.get("sedan_price", 500))
        if vehicle.get("vehicle_type") in ("SUV", "Van"):
            base = float(package.get("suv_price", base))
        elif vehicle.get("vehicle_type") in ("Pickup", "Off-Road Vehicle"):
            base = float(package.get("truck_price", base))
        elif vehicle.get("vehicle_type") in ("Luxury Car", "Sports Car"):
            base = round(base * (1 + int(package.get("luxury_car_surcharge_percent", 0) or 0) / 100.0), 2)
        addons = []
        for desc, cost in random.sample([("Odor removal", 150), ("Pet hair removal", 120), ("Engine bay cleaning", 180), ("Headlight restoration", 250), ("Leather conditioning", 200), ("Ceramic glass coating", 350), ("Wheel deep clean", 150), ("Trim restoration", 220)], k=random.randint(0, 3)):
            addons.append({"service": desc, "price": float(cost)})
        addons_total = round(sum(a["price"] for a in addons), 2)
        surcharge = round(random.uniform(0, 200), 2) if vehicle.get("paint_condition") in ("Swirled", "Oxidized", "Heavily Scratched") or random.choice([False, False, True]) else 0.0
        subtotal = round(base + addons_total + surcharge, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        return {
            "appointment_id": f"cdap_{secrets.token_hex(5)}",
            "booking_reference": f"CDA-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "city": studio.get("city"),
            "vehicle_id": vehicle.get("vehicle_id"),
            "vehicle_make": vehicle.get("make"),
            "vehicle_model": vehicle.get("model"),
            "vehicle_year": vehicle.get("year"),
            "vehicle_type": vehicle.get("vehicle_type"),
            "vehicle_plate": vehicle.get("plate_number"),
            "vehicle_color": vehicle.get("color"),
            "owner_name": vehicle.get("license_owner_name"),
            "owner_phone": vehicle.get("owner_phone"),
            "detailer_id": detailer.get("detailer_id"),
            "detailer_name": detailer.get("name"),
            "bay_number": detailer.get("bay_number"),
            "package_name": package.get("name"),
            "services": package.get("included_services", []),
            "service_date": day.isoformat(),
            "drop_off_time": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "estimated_completion_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "estimated_duration_hours": package.get("duration_hours"),
            "paint_condition_on_arrival": vehicle.get("paint_condition"),
            "interior_condition_on_arrival": vehicle.get("interior_condition"),
            "odometer_in_km": vehicle.get("odometer_km"),
            "odometer_out_km": int(vehicle.get("odometer_km", 0) or 0) + random.randint(0, 3),
            "fuel_level_percent": random.randint(5, 95),
            "existing_damage_notes": random.choice(["", "Existing scratch rear bumper noted", "Curb rash front right wheel", "Small chip on hood", "No existing damage"]),
            "walk_around_photos": random.randint(4, 20),
            "valuables_removed": random.choice([True, True, False]),
            "keys_checkin": True,
            "base_price": base,
            "surcharge": surcharge,
            "addons": addons,
            "addons_total": addons_total,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "SHINE10", "CERAMIC15", "FIRST20"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5]), 2),
            "booking_channel": random.choice(["Phone", "Website", "WhatsApp", "Walk-in", "App", "Instagram"]),
            "complimentary_pickup": random.choice([False, False, True]),
            "customer_waiting": random.choice([False, True]),
            "loaner_car": random.choice([False, False, True]) if duration >= 360 else False,
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "quality_check_passed": random.choice([True, False]) if day <= date.today() and random.choice([False, True]) else None,
            "customer_rating": random.randint(3, 5) if day <= date.today() and random.choice([True, False]) else None,
            "tip_amount": round(random.uniform(0, 100), 2) if random.choice([False, False, True]) else 0.0,
            "status": status or random.choice(self.APPOINTMENT_STATUSES),
            "notes": random.choice(["", "Customer wants swirl removal", "Pet hair in back seat", "Please take before photos", "Customer waiting in lounge", "No fragrance spray"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Car Detailing Record")
    def generate_car_detailing_record(self, appointment=None, detailer=None, vehicle=None, status=None):
        """Generates a completed detailing record with steps, products, condition change, quality checks and status.

        Arguments:
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``detailer`` (default ``None``): Optional detailer value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``record_id``, ``record_number``, ``appointment_id``, ``booking_reference``, ``studio_name``, ``city``, ``vehicle_id``, ``vehicle_make``, ``vehicle_model``, ``vehicle_type``, ``vehicle_plate``, ``owner_name``, ``detailer_id``, ``detailer_name``, ``service_date``, ``start_time``, ``duration_minutes``, ``package_name``, ``services_performed``, ``paint_condition_before``, ``paint_condition_after``, ``interior_condition_before``, ``interior_condition_after``, ``paint_correction_stage``, ``paint_correction_percent_improvement``, ``ceramic_coating_applied``, ``ceramic_brand``, ``ceramic_layers``, ``wax_or_sealant``, ``clay_bar_done``, ``engine_bay_cleaned``, ``headlights_restored``, ``odor_removed``, ``pet_hair_removed``, ``leather_conditioned``, ``glass_coated``, ``products_used``, ``machines_used``, ``issues_found``, ``issues_reported_to_owner``, ``before_photos``, ``after_photos``, ``after_photo_url``, ``quality_check_passed``, ``quality_check_by``, ``rework_required``, ``rework_notes``, ``warranty_months``, ``maintenance_tips``, ``customer_satisfaction``, ``rebooked``, ``next_recommended_date``, ``tip_amount``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Car Detailing Record |
        """
        appointment = appointment or self.generate_car_detailing_appointment()
        vehicle = vehicle or {"vehicle_id": appointment.get("vehicle_id"), "make": appointment.get("vehicle_make"), "model": appointment.get("vehicle_model"), "vehicle_type": appointment.get("vehicle_type"), "plate_number": appointment.get("vehicle_plate")}
        detailer = detailer or {"detailer_id": appointment.get("detailer_id"), "name": appointment.get("detailer_name")}
        return {
            "record_id": f"cdrc_{secrets.token_hex(5)}",
            "record_number": f"CDR-{random.randint(100000, 999999)}",
            "appointment_id": appointment.get("appointment_id"),
            "booking_reference": appointment.get("booking_reference"),
            "studio_name": appointment.get("studio_name"),
            "city": appointment.get("city"),
            "vehicle_id": vehicle.get("vehicle_id") or appointment.get("vehicle_id"),
            "vehicle_make": vehicle.get("make") or appointment.get("vehicle_make"),
            "vehicle_model": vehicle.get("model") or appointment.get("vehicle_model"),
            "vehicle_type": vehicle.get("vehicle_type") or appointment.get("vehicle_type"),
            "vehicle_plate": vehicle.get("plate_number") or appointment.get("vehicle_plate"),
            "owner_name": appointment.get("owner_name"),
            "detailer_id": detailer.get("detailer_id"),
            "detailer_name": detailer.get("name"),
            "service_date": appointment.get("service_date"),
            "start_time": appointment.get("drop_off_time"),
            "duration_minutes": appointment.get("duration_minutes"),
            "package_name": appointment.get("package_name"),
            "services_performed": appointment.get("services", []),
            "paint_condition_before": appointment.get("paint_condition_on_arrival", random.choice(self.PAINT_CONDITIONS)),
            "paint_condition_after": random.choice(["excellent", "mirror finish", "glossy", "smooth", "swirl-free", "deep shine", "protected"]),
            "interior_condition_before": appointment.get("interior_condition_on_arrival", random.choice(self.INTERIOR_CONDITIONS)),
            "interior_condition_after": random.choice(["clean", "fresh", "spotless", "like new", "detailed", "freshly conditioned"]),
            "paint_correction_stage": random.choice(["none", "one-step", "two-step", "three-step", "heavy cut", "finishing polish"]),
            "paint_correction_percent_improvement": random.choice([0, 0, 60, 75, 85, 90, 95]),
            "ceramic_coating_applied": "Ceramic Coating" in (appointment.get("services") or []) or random.choice([False, False, True]),
            "ceramic_brand": random.choice(["Gtechniq", "Gyeon", "CarPro", "XPEL", "Ceramic Pro", "3M"]) if random.choice([False, True]) else None,
            "ceramic_layers": random.randint(1, 3) if random.choice([False, True]) else 0,
            "wax_or_sealant": random.choice([True, True, False]),
            "clay_bar_done": random.choice([True, True, False]),
            "engine_bay_cleaned": random.choice([False, False, True]),
            "headlights_restored": random.choice([False, False, True]),
            "odor_removed": random.choice([False, False, True]),
            "pet_hair_removed": random.choice([False, False, True]),
            "leather_conditioned": random.choice([True, True, False]),
            "glass_coated": random.choice([False, True]),
            "products_used": random.sample(["pH-neutral shampoo", "Iron remover", "Tar remover", "Clay bar", "Compound", "Polish", "IPA wipe", "Ceramic coating", "Wax", "Sealant", "Leather conditioner", "Glass cleaner", "Tire dressing"], k=random.randint(4, 8)),
            "machines_used": random.sample(["DA polisher", "Rotary polisher", "Steam cleaner", "Extraction machine", "Air blower", "Pressure washer", "Wet vacuum"], k=random.randint(2, 5)),
            "issues_found": random.sample(["None", "None", "Chips on hood", "Scratch on rear door", "Mold in AC vents", "Faded trim", "Cracked headlight", "Worn tires"], k=random.randint(1, 2)),
            "issues_reported_to_owner": random.choice([True, True, False]),
            "before_photos": random.randint(4, 20),
            "after_photos": random.randint(4, 20),
            "after_photo_url": f"https://cdn.detailing.example.sa/records/{secrets.token_hex(4)}-after.jpg",
            "quality_check_passed": random.choice([True, True, True, False]),
            "quality_check_by": self._person(),
            "rework_required": random.choice([False, False, False, True]),
            "rework_notes": random.choice([None, None, None, "Left water spots on hood", "Missed dust in vents", "Tire dressing uneven"]),
            "warranty_months": random.choice([0, 3, 6, 12, 24, 60]),
            "maintenance_tips": random.choice(["", "Use pH-neutral shampoo", "Avoid automatic car washes", "Maintenance wash in 3 months", "Keep ceramic coating dry for 24h", "Park in shade when possible"]),
            "customer_satisfaction": random.choice([None, None, 4, 5, 5, 3]),
            "rebooked": random.choice([True, True, False]),
            "next_recommended_date": (date.today() + timedelta(days=random.choice([30, 90, 180, 365]))).isoformat(),
            "tip_amount": float(appointment.get("tip_amount", 0) or 0),
            "currency": "SAR",
            "status": status or random.choice(["completed", "completed", "completed", "completed", "reviewed", "archived"]),
            "notes": random.choice(["", "Showroom finish achieved", "Owner very impressed", "Ceramic coating looks great", "Needs maintenance in 3 months", "Interior smells fresh"]),
        }

    @keyword("Generate Car Detailing Membership")
    def generate_car_detailing_membership(self, studio=None, vehicle=None, owner_name=None, tier=None, status=None):
        """Generates a car detailing membership with tier, price, benefits, usage, dates, payment and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``owner_name`` (default ``None``): Optional owner name override.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``studio_id``, ``studio_name``, ``city``, ``vehicle_id``, ``vehicle_make``, ``vehicle_model``, ``vehicle_plate``, ``owner_name``, ``owner_phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``washes_included``, ``washes_used``, ``interior_cleans_included``, ``interior_cleans_used``, ``discount_percent``, ``free_wax``, ``free_tire_dressing``, ``free_ceramic_inspection``, ``priority_booking``, ``free_pickup_dropoff``, ``complimentary_loaner``, ``maintenance_reminder``, ``paint_inspection``, ``wheel_cleaning_included``, ``member_since``, ``payment_method``, ``payment_status``, ``loyalty_points``, ``total_saved``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``Platinum``, ``Fleet``, ``Ceramic Care``.

        Example:
        | ${result}= | Generate Car Detailing Membership |
        """
        studio = studio or self.generate_car_detailing_studio()
        vehicle = vehicle or self.generate_detailing_vehicle()
        owner_name = owner_name or vehicle.get("license_owner_name")
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 199, "Silver": 399, "Gold": 699, "Platinum": 1199, "Fleet": 1999, "Ceramic Care": 899}
        price = round(float(price_map.get(tier, 399)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        washes = {"Basic": 2, "Silver": 4, "Gold": 4, "Platinum": 8, "Fleet": 20, "Ceramic Care": 2}.get(tier, 2)
        return {
            "membership_id": f"cdms_{secrets.token_hex(5)}",
            "membership_number": f"CDM-{random.randint(100000, 999999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "city": studio.get("city"),
            "vehicle_id": vehicle.get("vehicle_id"),
            "vehicle_make": vehicle.get("make"),
            "vehicle_model": vehicle.get("model"),
            "vehicle_plate": vehicle.get("plate_number"),
            "owner_name": owner_name,
            "owner_phone": vehicle.get("owner_phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "washes_included": washes,
            "washes_used": random.randint(0, min(washes, 8)),
            "interior_cleans_included": {"Basic": 0, "Silver": 1, "Gold": 2, "Platinum": 4, "Fleet": 4, "Ceramic Care": 1}.get(tier, 1),
            "interior_cleans_used": random.randint(0, 3),
            "discount_percent": {"Basic": 10, "Silver": 15, "Gold": 20, "Platinum": 25, "Fleet": 30, "Ceramic Care": 20}.get(tier, 10),
            "free_wax": random.choice([True, True, False]),
            "free_tire_dressing": random.choice([True, True, False]),
            "free_ceramic_inspection": tier == "Ceramic Care" or random.choice([False, False, True]),
            "priority_booking": tier in ("Gold", "Platinum", "Fleet", "Ceramic Care"),
            "free_pickup_dropoff": tier in ("Platinum", "Fleet") or random.choice([False, True]),
            "complimentary_loaner": tier == "Platinum" or random.choice([False, False, True]),
            "maintenance_reminder": random.choice([True, True, False]),
            "paint_inspection": random.choice([False, True]),
            "wheel_cleaning_included": True,
            "member_since": start.isoformat(),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 2500), 2),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Luxury car owner", "Regular maintenance customer", "Loves ceramic coating", "Fleet account", "Prefers weekends"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Car Detailing Invoice")
    def generate_car_detailing_invoice(self, studio=None, appointment=None, vehicle=None, discount_percent=None, status=None):
        """Generates a car detailing invoice with package, services, addons, discount, VAT, payment and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``studio_id``, ``studio_name``, ``city``, ``appointment_id``, ``booking_reference``, ``vehicle_id``, ``vehicle_make``, ``vehicle_model``, ``vehicle_plate``, ``owner_name``, ``owner_phone``, ``billing_address``, ``invoice_date``, ``due_date``, ``service_date``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``promo_code``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_applied``, ``membership_applied``, ``membership_number``, ``installment_plan``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Car Detailing Invoice |
        """
        studio = studio or self.generate_car_detailing_studio()
        appointment = appointment or self.generate_car_detailing_appointment(studio=studio)
        vehicle = vehicle or {"make": appointment.get("vehicle_make"), "model": appointment.get("vehicle_model"), "plate_number": appointment.get("vehicle_plate")}
        lines = [
            {"description": f"{appointment.get('package_name', 'Detailing')} package - {appointment.get('vehicle_make')} {appointment.get('vehicle_model')}", "quantity": 1, "unit_price": float(appointment.get("base_price", 500)), "line_total": round(float(appointment.get("base_price", 500)), 2)},
        ]
        for addon in appointment.get("addons", []) or []:
            lines.append({"description": addon.get("service", "Add-on"), "quantity": 1, "unit_price": float(addon.get("price", 0)), "line_total": float(addon.get("price", 0))})
        surcharge = float(appointment.get("surcharge", 0) or 0)
        if surcharge > 0:
            lines.append({"description": "Condition / vehicle size surcharge", "quantity": 1, "unit_price": surcharge, "line_total": round(surcharge, 2)})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0, 15.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"cdinv_{secrets.token_hex(5)}",
            "invoice_number": f"CDI-{today.year}-{random.randint(100000, 999999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "city": studio.get("city"),
            "appointment_id": appointment.get("appointment_id"),
            "booking_reference": appointment.get("booking_reference"),
            "vehicle_id": appointment.get("vehicle_id"),
            "vehicle_make": vehicle.get("make"),
            "vehicle_model": vehicle.get("model"),
            "vehicle_plate": vehicle.get("plate_number"),
            "owner_name": appointment.get("owner_name"),
            "owner_phone": appointment.get("owner_phone"),
            "billing_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {studio.get('city')}",
            "invoice_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 15, 30]))).isoformat(),
            "service_date": appointment.get("service_date"),
            "lines": lines,
            "lines_count": len(lines),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "promo_code": appointment.get("promo_code"),
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "deposit_applied": float(appointment.get("deposit_paid", 0) or 0),
            "membership_applied": random.choice([False, False, False, True]),
            "membership_number": f"CDM-{random.randint(100000, 999999)}" if random.choice([False, True]) else None,
            "installment_plan": random.choice([None, None, "2 months", "3 months"]),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Thank you for your business", "Ceramic coating warranty attached", "Maintenance visit recommended in 6 months", "Paid in full", "Pickup and delivery included"]),
        }
