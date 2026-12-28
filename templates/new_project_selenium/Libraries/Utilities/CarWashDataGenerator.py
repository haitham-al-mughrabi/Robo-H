import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CarWashDataGenerator:
    """
    Robot Framework library for car-wash/auto-detailing test data: packages,
    vehicles, wash orders, service bays, memberships, inspections and reviews.

    Examples:
    | ${package}= | Generate Wash Package | package_type="Premium" |
    | ${order}= | Generate Car Wash Order | package=${package} |
    | ${sub}= | Generate Car Wash Membership | plan="Monthly" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PACKAGES = [
        ("Express Exterior", 35, 15), ("Standard Wash", 55, 25), ("Premium Wash", 85, 40),
        ("Full Detailing", 250, 120), ("Interior Deep Clean", 180, 90), ("Ceramic Coating", 950, 300),
        ("Engine Bay Cleaning", 120, 45), ("Headlight Restoration", 140, 50), ("Paint Correction", 650, 240),
        ("VIP Wash", 150, 60),
    ]
    VEHICLE_TYPES = ["Sedan", "SUV", "Hatchback", "Pickup", "Van", "Minibus", "Coupe", "Truck", "Motorcycle"]
    VEHICLE_COLORS = ["White", "Black", "Silver", "Grey", "Blue", "Red", "Brown", "Beige", "Green"]
    MAKES = ["Toyota", "Hyundai", "Nissan", "Honda", "Chevrolet", "Ford", "Kia", "Mazda", "BMW", "Mercedes", "Lexus", "GMC", "Isuzu"]
    SERVICE_STATUSES = ["scheduled", "checked_in", "waiting", "washing", "drying", "detailing", "quality_check", "ready", "completed", "cancelled"]
    BAY_TYPES = ["Express Bay", "Standard Bay", "Detailing Bay", "Truck Bay", "Interior Bay"]
    MEMBERSHIP_PLANS = {"Basic": (199, 4, 10), "Plus": (349, 8, 15), "Premium": (599, 12, 20), "Unlimited": (899, 999, 0)}
    PAYMENT_METHODS = ["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card", "Monthly Account"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    PLATE_LETTERS = "أبتثجحخدذرزسشصضطظعغفقكلمنهوي"

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CarWashDataGenerator.FIRST_NAMES)} {random.choice(CarWashDataGenerator.LAST_NAMES)}"

    @keyword("Get Car Wash Packages")
    def get_car_wash_packages(self):
        """Returns supported wash packages with base price and duration.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``package``, ``price``, ``duration_minutes``, ``currency``.

        Example:
        | ${values}= | Get Car Wash Packages |
        """
        return [{"package": name, "price": price, "duration_minutes": minutes, "currency": "SAR"} for name, price, minutes in self.PACKAGES]

    @keyword("Get Vehicle Types")
    def get_vehicle_types(self):
        """Returns supported vehicle types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Vehicle Types |
        """
        return list(self.VEHICLE_TYPES)

    @keyword("Generate Wash Package")
    def generate_wash_package(self, package_name=None, package_type=None, price=None, duration_minutes=None):
        """Generates a car wash package with included services, price and duration.

        Arguments:
        - ``package_name`` (default ``None``): Optional package name override; a realistic value is chosen when omitted.
        - ``package_type`` (default ``None``): Optional package type override; a realistic value is chosen when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.

        Returns:
        Dictionary with keys: ``package_id``, ``package_code``, ``name``, ``package_type``, ``description``, ``services_included``, ``services_count``, ``duration_minutes``, ``price``, ``cost``, ``currency``, ``vehicle_types``, ``suitable_for_suv``, ``suv_extra_fee``, ``uses_water_liters``, ``eco_wash``, ``wax_included``, ``interior_included``, ``active``, ``popular``.

        Example:
        | ${result}= | Generate Wash Package |
        """
        if package_name:
            found = next((p for p in self.PACKAGES if package_name.lower() in p[0].lower()), None)
            name, base_price, base_duration = found or (package_name, price or random.uniform(40, 400), duration_minutes or random.randint(20, 120))
        elif package_type:
            pool = [p for p in self.PACKAGES if package_type.lower() in p[0].lower()] or self.PACKAGES
            name, base_price, base_duration = random.choice(pool)
        else:
            name, base_price, base_duration = random.choice(self.PACKAGES)
        package_price = round(float(price), 2) if price is not None else round(float(base_price) * random.uniform(0.95, 1.15), 2)
        duration = int(duration_minutes) if duration_minutes is not None else int(base_duration)
        services = random.sample(["Exterior wash", "Tire shine", "Window cleaning", "Interior vacuum", "Dashboard wipe", "Wax polish", "Engine cleaning", "Leather care", "Air freshener", "Underbody wash", "Clay bar", "Ceramic coat"], k=random.randint(3, 7))
        return {
            "package_id": f"pkg_{secrets.token_hex(4)}",
            "package_code": f"WP-{random.randint(1000, 9999)}",
            "name": name,
            "package_type": package_type or ("Express" if "Express" in name else "Premium" if "Premium" in name or "VIP" in name else "Standard"),
            "description": f"{name} including {', '.join(services[:3])}",
            "services_included": services,
            "services_count": len(services),
            "duration_minutes": duration,
            "price": package_price,
            "cost": round(package_price * random.uniform(0.25, 0.5), 2),
            "currency": "SAR",
            "vehicle_types": random.sample(self.VEHICLE_TYPES, k=random.randint(3, 7)),
            "suitable_for_suv": random.choice([True, True, False]),
            "suv_extra_fee": round(random.uniform(0, 40), 2),
            "uses_water_liters": random.randint(20, 400),
            "eco_wash": random.choice([False, False, True]),
            "wax_included": "Wax polish" in services,
            "interior_included": any("Interior" in s or "Leather" in s or "Dashboard" in s for s in services),
            "active": random.choice([True, True, True, False]),
            "popular": random.choice([False, False, True]),
        }

    @keyword("Generate Vehicle Profile")
    def generate_vehicle_profile(self, owner_name=None, vehicle_type=None, make=None, model=None, plate_number=None):
        """Generates a vehicle profile with plate, color, year, VIN, size category and notes.

        Arguments:
        - ``owner_name`` (default ``None``): Optional owner name override.
        - ``vehicle_type`` (default ``None``): Optional vehicle type override; a realistic value is chosen when omitted.
        - ``make`` (default ``None``): Optional vehicle make override.
        - ``model`` (default ``None``): Optional model override.
        - ``plate_number`` (default ``None``): Optional plate number value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``vehicle_id``, ``plate_number``, ``plate_type``, ``make``, ``model``, ``year``, ``vehicle_type``, ``color``, ``vin``, ``engine_size``, ``fuel_type``, ``seats``, ``size_category``, ``owner_name``, ``owner_phone``, ``insurance_expiry``, ``registration_expiry``, ``has_scratches``, ``has_dents``, ``interior_condition``, ``exterior_condition``, ``special_notes``, ``last_washed_date``, ``status``.

        Example:
        | ${result}= | Generate Vehicle Profile |
        """
        vehicle_type = vehicle_type or random.choice(self.VEHICLE_TYPES)
        if vehicle_type not in self.VEHICLE_TYPES:
            vehicle_type = "Sedan"
        make = make or random.choice(self.MAKES)
        plate = plate_number or f"{random.randint(1000, 9999)} {''.join(random.choices(self.PLATE_LETTERS, k=3))} {random.choice(['أ', 'ب', 'ج', 'د', 'ر', 'س', 'ص', 'ط', 'ع', 'م', 'ن', 'هـ'])}"
        year = random.randint(2010, 2026)
        return {
            "vehicle_id": f"veh_{secrets.token_hex(4)}",
            "plate_number": plate,
            "plate_type": random.choice(["Private", "Private", "Public Transport", "Commercial", "Temporary"]),
            "make": make,
            "model": model or random.choice(["Corolla", "Camry", "Land Cruiser", "Accord", "Civic", "Sonata", "Tahoe", "Patrol", "Hilux", "Yaris", "X5", "GLC"]),
            "year": year,
            "vehicle_type": vehicle_type,
            "color": random.choice(self.VEHICLE_COLORS),
            "vin": f"{secrets.token_hex(8).upper()}{random.randint(100000, 999999)}",
            "engine_size": random.choice(["1.3L", "1.5L", "1.6L", "2.0L", "2.5L", "3.0L", "3.5L", "4.0L"]),
            "fuel_type": random.choice(["Petrol", "Petrol", "Diesel", "Hybrid", "Electric"]),
            "seats": random.choice([2, 5, 5, 7, 8, 15]),
            "size_category": "Large" if vehicle_type in ("SUV", "Pickup", "Van", "Minibus", "Truck") else "Small",
            "owner_name": owner_name or self._person(),
            "owner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "insurance_expiry": (date.today() + timedelta(days=random.randint(-30, 365))).isoformat(),
            "registration_expiry": (date.today() + timedelta(days=random.randint(-30, 365))).isoformat(),
            "has_scratches": random.choice([True, False]),
            "has_dents": random.choice([True, False]),
            "interior_condition": random.choice(["clean", "clean", "dirty", "very_dirty", "pet hair", "stains"]),
            "exterior_condition": random.choice(["clean", "dusty", "muddy", "dirty", "tree sap", "bird droppings"]),
            "special_notes": random.choice(["", "No pressure on convertible top", "Baby seat inside", "Remove personal items", "Sensitive paint", "Sunroof must be closed"]),
            "last_washed_date": (date.today() - timedelta(days=random.randint(0, 90))).isoformat(),
            "status": random.choice(["active", "active", "active", "inactive", "sold"]),
        }

    @keyword("Generate Car Wash Order")
    def generate_car_wash_order(self, customer_name=None, vehicle=None, package=None, days_ahead=None, time=None, status=None):
        """Generates a car wash order with vehicle, package, extras, VAT and status.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``time`` (default ``None``): Optional time value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``vehicle_id``, ``plate_number``, ``vehicle_description``, ``vehicle_type``, ``package_id``, ``package_name``, ``services_included``, ``extras``, ``extras_total``, ``service_date``, ``start_time``, ``start_at``, ``duration_minutes``, ``estimated_completion_at``, ``bay``, ``attendant``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``membership_used``, ``waiting_customer``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Car Wash Order |
        """
        vehicle = vehicle or self.generate_vehicle_profile()
        package = package or self.generate_wash_package()
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 0, 1, 2, 3, 5, 7]))
        slot = time or random.choice(["08:00", "09:00", "10:00", "11:30", "13:00", "15:00", "16:30", "18:00", "19:30"])
        hour, minute = [int(part) for part in slot.split(":")[:2]]
        base = float(package.get("price", 55))
        if vehicle.get("size_category") == "Large" and package.get("suv_extra_fee") is not None:
            base += float(package.get("suv_extra_fee", 0))
        extras = []
        extras_total = 0.0
        for extra, cost in random.sample([("Tire dressing", 20), ("Seat shampoo", 80), ("Ozone treatment", 60), ("Paint sealant", 120), ("Pet hair removal", 50), ("Headlight polish", 70), ("Wax upgrade", 45)], k=random.randint(0, 3)):
            extras.append({"extra": extra, "price": float(cost)})
            extras_total += cost
        subtotal = round(base + extras_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.0, 0.1, 0.15]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        return {
            "order_id": f"cwo_{secrets.token_hex(5)}",
            "order_number": f"CW-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "customer_name": customer_name or vehicle.get("owner_name"),
            "customer_phone": vehicle.get("owner_phone", f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}"),
            "vehicle_id": vehicle.get("vehicle_id"),
            "plate_number": vehicle.get("plate_number"),
            "vehicle_description": f"{vehicle.get('year')} {vehicle.get('make')} {vehicle.get('model')} ({vehicle.get('color')})",
            "vehicle_type": vehicle.get("vehicle_type"),
            "package_id": package.get("package_id"),
            "package_name": package.get("name"),
            "services_included": package.get("services_included", []),
            "extras": extras,
            "extras_total": extras_total,
            "service_date": day.isoformat(),
            "start_time": f"{hour:02d}:{minute:02d}",
            "start_at": self._iso(datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)),
            "duration_minutes": int(package.get("duration_minutes", 30)),
            "estimated_completion_at": self._iso(datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc) + timedelta(minutes=int(package.get("duration_minutes", 30)))),
            "bay": random.choice(self.BAY_TYPES) + f" {random.randint(1, 6)}",
            "attendant": self._person(),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "partially_paid"]),
            "membership_used": random.choice([None, None, f"MEM-{random.randint(100000, 999999)}"]),
            "waiting_customer": random.choice([True, True, False]),
            "status": status or random.choice(self.SERVICE_STATUSES),
            "notes": random.choice(["", "Customer waiting", "Remove valuables", "Pet hair in trunk", "Please vacuum under seats"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 120))),
        }

    @keyword("Generate Service Bay")
    def generate_service_bay(self, bay_number=None, bay_type=None, location=None, status=None):
        """Generates a car wash service bay with equipment, current vehicle and status.

        Arguments:
        - ``bay_number`` (default ``None``): Optional bay number value; the default or a generated value is used when omitted.
        - ``bay_type`` (default ``None``): Optional bay type override; a realistic value is chosen when omitted.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``bay_id``, ``bay_number``, ``bay_type``, ``location``, ``status``, ``capacity``, ``water_recycling``, ``pressure_washer``, ``foam_cannon``, ``vacuum_station``, ``drying_area``, ``lift_available``, ``current_plate``, ``current_order_id``, ``assigned_attendant``, ``queue_count``, ``average_wash_minutes``, ``last_cleaned_at``, ``temperature_c``, ``water_usage_liters_day``, ``notes``.

        Example:
        | ${result}= | Generate Service Bay |
        """
        bay_type = bay_type or random.choice(self.BAY_TYPES)
        number = str(bay_number) if bay_number is not None else str(random.randint(1, 12))
        return {
            "bay_id": f"bay_{secrets.token_hex(4)}",
            "bay_number": number,
            "bay_type": bay_type,
            "location": location or random.choice(["Ground Floor", "Upper Deck", "Outdoor Area", "Detailing Section", "Truck Lane"]),
            "status": status or random.choice(["available", "available", "available", "occupied", "cleaning", "maintenance", "out_of_service"]),
            "capacity": random.choice([1, 1, 1, 2]),
            "water_recycling": random.choice([True, False]),
            "pressure_washer": random.choice([True, True, False]),
            "foam_cannon": random.choice([True, True, False]),
            "vacuum_station": random.choice([True, True, False]),
            "drying_area": random.choice([True, False]),
            "lift_available": bay_type == "Detailing Bay" and random.choice([True, False]),
            "current_plate": self.generate_vehicle_profile()["plate_number"] if random.random() < 0.5 else None,
            "current_order_id": None,
            "assigned_attendant": self._person(),
            "queue_count": random.randint(0, 6),
            "average_wash_minutes": random.randint(15, 75),
            "last_cleaned_at": self._iso(self._now() - timedelta(minutes=random.randint(1, 180))),
            "temperature_c": round(random.uniform(18, 40), 1),
            "water_usage_liters_day": random.randint(200, 6000),
            "notes": random.choice(["", "High pressure", "New foam system", "Needs drainage check", "Truck height limit 3.2m"]),
        }

    @keyword("Generate Car Wash Membership")
    def generate_car_wash_membership(self, customer_name=None, vehicle=None, plan=None, start_days_ago=None, status=None):
        """Generates a car wash membership with plan, washes, discount and expiry.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``start_days_ago`` (default ``None``): Optional number of days before today when the record started.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``customer_name``, ``customer_phone``, ``vehicle_id``, ``plate_number``, ``plan``, ``monthly_fee``, ``washes_included``, ``washes_used``, ``washes_remaining``, ``unlimited``, ``discount_percent``, ``start_date``, ``end_date``, ``days_until_expiry``, ``auto_renew``, ``payment_method``, ``currency``, ``home_branch``, ``saved_amount``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Car Wash Membership |
        """
        vehicle = vehicle or self.generate_vehicle_profile()
        plan = plan or random.choice(list(self.MEMBERSHIP_PLANS.keys()))
        if plan not in self.MEMBERSHIP_PLANS:
            plan = "Plus"
        fee, washes, discount = self.MEMBERSHIP_PLANS[plan]
        start = date.today() - timedelta(days=int(start_days_ago) if start_days_ago is not None else random.randint(0, 300))
        end = start + timedelta(days=30)
        used = random.randint(0, min(washes, 20)) if washes < 999 else random.randint(0, 40)
        return {
            "membership_id": f"cwm_{secrets.token_hex(4)}",
            "membership_number": f"CWM-{random.randint(100000, 999999)}",
            "customer_name": customer_name or vehicle.get("owner_name"),
            "customer_phone": vehicle.get("owner_phone", f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}"),
            "vehicle_id": vehicle.get("vehicle_id"),
            "plate_number": vehicle.get("plate_number"),
            "plan": plan,
            "monthly_fee": float(fee),
            "washes_included": washes,
            "washes_used": used,
            "washes_remaining": None if washes >= 999 else max(0, washes - used),
            "unlimited": washes >= 999,
            "discount_percent": discount,
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_until_expiry": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "currency": "SAR",
            "home_branch": random.choice(["Riyadh Olaya", "Riyadh Malqa", "Jeddah Tahlia", "Dammam Corniche", "Khobar Mall"]),
            "saved_amount": round(used * random.uniform(35, 80), 2),
            "status": status or ("active" if end >= date.today() else random.choice(["expired", "cancelled", "frozen"])),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 300))),
        }

    @keyword("Generate Car Wash Inspection")
    def generate_car_wash_inspection(self, order=None, inspector_name=None, score=None, status=None):
        """Generates a wash quality inspection with scores, issues and rework status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``inspector_name`` (default ``None``): Optional inspector name override.
        - ``score`` (default ``None``): Optional score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_number``, ``order_id``, ``order_number``, ``plate_number``, ``package_name``, ``inspector_name``, ``inspection_time``, ``items``, ``overall_score``, ``passed``, ``issues``, ``photos_count``, ``customer_present``, ``rework_required``, ``rework_minutes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Car Wash Inspection |
        """
        order = order or self.generate_car_wash_order()
        overall = int(score) if score is not None else random.randint(70, 100)
        checklist = [
            ("Exterior body", random.randint(70, 100)), ("Windows & mirrors", random.randint(70, 100)),
            ("Wheels & tires", random.randint(70, 100)), ("Interior vacuum", random.randint(65, 100)),
            ("Dashboard & console", random.randint(70, 100)), ("Trunk", random.randint(70, 100)),
            ("Paint finish", random.randint(70, 100)), ("Odor check", random.randint(75, 100)),
        ]
        items = [{"item": name, "score": value, "passed": value >= 80, "notes": random.choice(["", "Clean", "Minor dust", "Water spots", "Needs re-wipe"])} for name, value in checklist]
        issues = [f"{item['item']}: {item['notes']}" for item in items if not item["passed"] or item["notes"] in ("Water spots", "Needs re-wipe")]
        return {
            "inspection_id": f"cwi_{secrets.token_hex(4)}",
            "inspection_number": f"CWI-{random.randint(100000, 999999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "plate_number": order.get("plate_number"),
            "package_name": order.get("package_name"),
            "inspector_name": inspector_name or self._person(),
            "inspection_time": self._iso(self._now() - timedelta(minutes=random.randint(1, 60))),
            "items": items,
            "overall_score": overall,
            "passed": overall >= 80 and not issues,
            "issues": issues,
            "photos_count": random.randint(0, 10),
            "customer_present": random.choice([True, True, False]),
            "rework_required": overall < 80 or bool(issues),
            "rework_minutes": random.randint(5, 30) if (overall < 80 or bool(issues)) else 0,
            "status": status or ("passed" if overall >= 80 and not issues else random.choice(["failed", "rework_requested", "passed_with_notes"])),
            "notes": random.choice(["", "Great finish", "Re-wipe windows", "Vacuum rear seats again", "Customer satisfied"]),
        }

    @keyword("Generate Car Wash Review")
    def generate_car_wash_review(self, customer_name=None, rating=None, order=None):
        """Generates a car wash customer review with ratings, comment and response.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``rating`` (default ``None``): Optional review/test rating override.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``review_id``, ``customer_name``, ``order_id``, ``plate_number``, ``package_name``, ``rating``, ``wash_quality_rating``, ``service_rating``, ``wait_time_rating``, ``value_rating``, ``comment``, ``recommended``, ``would_return``, ``created_at``, ``response``, ``helpful_count``, ``status``.

        Example:
        | ${result}= | Generate Car Wash Review |
        """
        rating = int(rating) if rating is not None else random.choice([2, 3, 4, 4, 5, 5, 5])
        order = order or self.generate_car_wash_order()
        comments = {
            1: ["Terrible wash and rude staff.", "Scratched my car and refused responsibility."],
            2: ["Wash was average, windows still dirty.", "Long wait for a basic wash."],
            3: ["Decent wash, fair price.", "Good service but waiting area is small."],
            4: ["Great wash and friendly staff!", "Car looks clean and fresh inside.", "Good value for the price."],
            5: ["Amazing detailing job!", "Best car wash experience, highly recommended!", "My car looks brand new!"],
        }
        return {
            "review_id": f"cwr_{secrets.token_hex(4)}",
            "customer_name": customer_name or order.get("customer_name"),
            "order_id": order.get("order_id"),
            "plate_number": order.get("plate_number"),
            "package_name": order.get("package_name"),
            "rating": rating,
            "wash_quality_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "service_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "wait_time_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "value_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "comment": random.choice(comments.get(rating, comments[4])),
            "recommended": rating >= 4,
            "would_return": rating >= 3,
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 20))),
            "response": random.choice([None, None, "Thank you for your feedback!", "We are sorry and would like to make it right.", "See you next time!"]),
            "helpful_count": random.randint(0, 50),
            "status": random.choice(["published", "published", "pending_moderation", "hidden"]),
        }
