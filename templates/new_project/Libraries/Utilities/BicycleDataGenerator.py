import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BicycleDataGenerator:
    """
    Robot Framework library for bicycle-shop/rental test data: bike models,
    rental stations, rentals, repair jobs, accessories and maintenance records.

    Examples:
    | ${bike}= | Generate Bicycle Model | bike_type="Mountain" |
    | ${rental}= | Generate Bicycle Rental | bike=${bike} |
    | ${repair}= | Generate Bicycle Repair Job | bike=${bike} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BIKE_TYPES = ["Road", "Mountain", "Hybrid", "City", "Electric", "Kids", "BMX", "Folding", "Gravel", "Touring", "Cargo"]
    FRAME_MATERIALS = ["Aluminum", "Carbon Fiber", "Steel", "Titanium", "Chromoly"]
    BRAKE_TYPES = ["Disc Hydraulic", "Disc Mechanical", "Rim V-Brake", "Cantilever", "Coaster"]
    STATIONS = ["Riyadh Olaya Station", "King Abdullah Park Station", "Jeddah Corniche Station", "AlUla Trail Hub", "Dammam Waterfront Station", "University Campus Station"]
    ACCESSORIES = [
        ("Helmet", 120), ("Front Light", 65), ("Rear Light", 45), ("Bike Lock", 85), ("Water Bottle", 30),
        ("Phone Mount", 55), ("Pump", 70), ("Saddle Cover", 35), ("Rack Bag", 150), ("Gloves", 60), ("Bell", 25), ("Kickstand", 40),
    ]
    REPAIR_TYPES = ["Flat Tire Fix", "Brake Adjustment", "Gear Tuning", "Chain Replacement", "Wheel Truing", "Full Service", "Bearing Service", "Suspension Service", "E-Bike Diagnostics", "Frame Alignment"]
    RENTAL_STATUSES = ["reserved", "picked_up", "in_use", "returned", "returned", "late", "cancelled", "damaged"]
    REPAIR_STATUSES = ["received", "diagnosed", "waiting_parts", "in_progress", "ready", "completed", "completed", "cancelled"]
    MAINTENANCE_TYPES = ["Pre-Ride Check", "Tire Pressure", "Chain Lubrication", "Brake Pad Replacement", "Drivetrain Clean", "Wheel Check", "Battery Check", "Full Tune-Up"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "AlUla", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BicycleDataGenerator.FIRST_NAMES)} {random.choice(BicycleDataGenerator.LAST_NAMES)}"

    @keyword("Get Bicycle Types")
    def get_bicycle_types(self):
        """Returns supported bicycle types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bicycle Types |
        """
        return list(self.BIKE_TYPES)

    @keyword("Get Bicycle Accessories")
    def get_bicycle_accessories(self):
        """Returns supported bicycle accessories with base prices.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``accessory``, ``price``, ``currency``.

        Example:
        | ${values}= | Get Bicycle Accessories |
        """
        return [{"accessory": name, "price": price, "currency": "SAR"} for name, price in self.ACCESSORIES]

    @keyword("Generate Bicycle Model")
    def generate_bicycle_model(self, name=None, bike_type=None, frame_material=None, price=None, stock_quantity=None):
        """Generates a bicycle model with specs, components, price and stock.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``bike_type`` (default ``None``): Optional bike type override; a realistic value is chosen when omitted.
        - ``frame_material`` (default ``None``): Optional frame material value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``stock_quantity`` (default ``None``): Optional stock quantity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``bike_id``, ``sku``, ``name``, ``brand``, ``bike_type``, ``frame_material``, ``frame_size``, ``wheel_size``, ``weight_kg``, ``gears``, ``brake_type``, ``suspension``, ``tire_width_mm``, ``electric``, ``motor_watts``, ``battery_wh``, ``range_km``, ``frame_color``, ``price``, ``cost``, ``currency``, ``daily_rental_rate``, ``stock_quantity``, ``available_for_rent``, ``rental_units``, ``warranty_months``, ``year``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Bicycle Model |
        """
        bike_type = bike_type or random.choice(self.BIKE_TYPES)
        if bike_type not in self.BIKE_TYPES:
            raise ValueError(f"Unsupported bike_type '{bike_type}'")
        frame = frame_material or random.choice(self.FRAME_MATERIALS)
        brand = random.choice(["Saudi Bike Co.", "Trek", "Giant", "Specialized", "Cannondale", "Merida", "Scott", "Bianchi", "Local Brand"])
        model = name or f"{brand} {random.choice(['Trail', 'Urban', 'Aero', 'Summit', 'Cruiser', 'Volt', 'Pro', 'City'])} {random.randint(1, 9)}"
        bike_price = round(float(price), 2) if price is not None else round(random.uniform(450, 18000), 2)
        stock = int(stock_quantity) if stock_quantity is not None else random.randint(0, 25)
        return {
            "bike_id": f"bike_{secrets.token_hex(4)}",
            "sku": f"BK-{bike_type[:3].upper()}-{random.randint(1000, 9999)}",
            "name": model,
            "brand": brand,
            "bike_type": bike_type,
            "frame_material": frame,
            "frame_size": random.choice(["XS", "S", "M", "L", "XL", "48cm", "52cm", "54cm", "56cm", "58cm"]),
            "wheel_size": random.choice(["20 inch", "24 inch", "26 inch", "27.5 inch", "29 inch", "700c"]),
            "weight_kg": round(random.uniform(6.5, 22.0), 1),
            "gears": random.choice([1, 7, 8, 9, 10, 11, 12, 18, 21, 24, 27]),
            "brake_type": random.choice(self.BRAKE_TYPES),
            "suspension": random.choice(["None", "Front", "Full", "Front (100mm)", "Rear"]),
            "tire_width_mm": random.choice([25, 28, 32, 35, 38, 40, 45, 50]),
            "electric": bike_type == "Electric",
            "motor_watts": random.choice([250, 350, 500, 750]) if bike_type == "Electric" else 0,
            "battery_wh": random.choice([360, 500, 630, 750]) if bike_type == "Electric" else 0,
            "range_km": random.choice([40, 60, 80, 120, 150]) if bike_type == "Electric" else 0,
            "frame_color": random.choice(["Black", "White", "Blue", "Red", "Green", "Grey", "Orange", "Silver", "Yellow"]),
            "price": bike_price,
            "cost": round(bike_price * random.uniform(0.45, 0.65), 2),
            "currency": "SAR",
            "daily_rental_rate": round(random.uniform(35, 180), 2),
            "stock_quantity": stock,
            "available_for_rent": random.choice([True, True, False]),
            "rental_units": random.randint(0, 10),
            "warranty_months": random.choice([12, 24, 36, 60]),
            "year": random.randint(2022, 2026),
            "status": "out_of_stock" if stock == 0 else random.choice(["active", "active", "active", "sale", "discontinued"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Rental Station")
    def generate_rental_station(self, name=None, city=None, station_type=None, docks=None, status=None):
        """Generates a bike rental station with docks, availability, features and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``station_type`` (default ``None``): Optional station type override; a realistic value is chosen when omitted.
        - ``docks`` (default ``None``): Optional docks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``station_id``, ``station_code``, ``name``, ``city``, ``address``, ``latitude``, ``longitude``, ``station_type``, ``total_docks``, ``available_bikes``, ``available_e_bikes``, ``empty_docks``, ``broken_docks``, ``opening_time``, ``closing_time``, ``pricing_single_ride``, ``pricing_hourly``, ``pricing_day``, ``payment_methods``, ``has_repair_stand``, ``has_helmet_vending``, ``shelter``, ``security_camera``, ``last_rebalance_time``, ``bikes_needed_rebalance``, ``status``, ``currency``.

        Example:
        | ${result}= | Generate Rental Station |
        """
        city = city or random.choice(self.CITIES)
        station_type = station_type or random.choice(["Self-Service", "Staffed", "Automated Kiosk", "Hotels/Resort", "Park Station", "Campus"])
        total_docks = int(docks) if docks is not None else random.randint(8, 40)
        available_bikes = random.randint(0, total_docks)
        return {
            "station_id": f"stn_{secrets.token_hex(4)}",
            "station_code": f"BS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name or random.choice(self.STATIONS),
            "city": city,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Corniche Road', 'University Avenue', 'Park Main Gate'])}, {city}",
            "latitude": round(random.uniform(18.0, 30.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "station_type": station_type,
            "total_docks": total_docks,
            "available_bikes": available_bikes,
            "available_e_bikes": min(available_bikes, random.randint(0, max(1, available_bikes // 2))),
            "empty_docks": total_docks - available_bikes,
            "broken_docks": random.randint(0, max(1, total_docks // 20)),
            "opening_time": random.choice(["06:00", "07:00", "24h"]),
            "closing_time": random.choice(["22:00", "23:00", "24h"]),
            "pricing_single_ride": round(random.uniform(5, 20), 2),
            "pricing_hourly": round(random.uniform(10, 35), 2),
            "pricing_day": round(random.uniform(50, 120), 2),
            "payment_methods": random.sample(["Mada", "Apple Pay", "STC Pay", "App Wallet", "Cash"], k=random.randint(2, 4)),
            "has_repair_stand": random.choice([True, False]),
            "has_helmet_vending": random.choice([True, False]),
            "shelter": random.choice([True, False]),
            "security_camera": random.choice([True, True, False]),
            "last_rebalance_time": self._iso(self._now() - timedelta(minutes=random.randint(5, 180))),
            "bikes_needed_rebalance": available_bikes < max(1, total_docks // 5) or available_bikes > total_docks * 0.9,
            "status": status or random.choice(["operational", "operational", "operational", "low_bikes", "full_docks", "maintenance", "offline"]),
            "currency": "SAR",
        }

    @keyword("Generate Bicycle Rental")
    def generate_bicycle_rental(self, customer_name=None, bike=None, station=None, days_from_now=None, hours=None, status=None):
        """Generates a bicycle rental with bike, station, duration, fees, deposit and status.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``bike`` (default ``None``): Optional bike value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``customer_name``, ``customer_phone``, ``customer_id_number``, ``bike_id``, ``bike_name``, ``bike_type``, ``station_id``, ``station_name``, ``city``, ``pickup_date``, ``pickup_time``, ``pickup_at``, ``expected_return_at``, ``actual_return_at``, ``duration_hours``, ``hourly_rate``, ``base_fee``, ``extras``, ``extras_total``, ``subtotal``, ``vat``, ``total``, ``deposit``, ``deposit_refunded``, ``currency``, ``payment_method``, ``payment_status``, ``helmet_provided``, ``damage_reported``, ``damage_notes``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Bicycle Rental |
        """
        bike = bike or self.generate_bicycle_model()
        station = station or self.generate_rental_station(city=random.choice(self.CITIES))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7]))
        duration_hours = float(hours) if hours is not None else random.choice([1, 2, 3, 4, 6, 8, 24, 48])
        start_hour = random.randint(6, 18)
        start_dt = datetime(day.year, day.month, day.day, start_hour, random.choice([0, 15, 30]), tzinfo=timezone.utc)
        hourly_rate = float(station.get("pricing_hourly", 20))
        if duration_hours >= 24:
            base = round(float(station.get("pricing_day", 80)) * (duration_hours / 24.0), 2)
        else:
            base = round(hourly_rate * duration_hours, 2)
        extras = []
        extras_total = 0.0
        for extra, cost in random.sample(self.ACCESSORIES, k=random.randint(0, 3)):
            if extra in ("Helmet", "Bike Lock", "Front Light", "Rear Light", "Phone Mount"):
                extras.append({"item": extra, "price": float(cost)})
                extras_total += cost
        subtotal = round(base + extras_total, 2)
        vat = round(subtotal * 0.15, 2)
        deposit = round(random.uniform(50, 300), 2)
        return {
            "rental_id": f"brt_{secrets.token_hex(5)}",
            "rental_number": f"RENT-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "customer_id_number": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "bike_id": bike.get("bike_id"),
            "bike_name": bike.get("name"),
            "bike_type": bike.get("bike_type"),
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "city": station.get("city"),
            "pickup_date": day.isoformat(),
            "pickup_time": start_dt.strftime("%H:%M"),
            "pickup_at": self._iso(start_dt),
            "expected_return_at": self._iso(start_dt + timedelta(hours=duration_hours)),
            "actual_return_at": self._iso(start_dt + timedelta(hours=duration_hours + random.uniform(-0.3, 1.0))) if random.random() < 0.5 else None,
            "duration_hours": duration_hours,
            "hourly_rate": hourly_rate,
            "base_fee": base,
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "deposit": deposit,
            "deposit_refunded": random.choice([True, True, False]),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "App Wallet", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "pending", "partial"]),
            "helmet_provided": any(e["item"] == "Helmet" for e in extras),
            "damage_reported": random.choice([False, False, False, True]),
            "damage_notes": random.choice([None, None, "Scratch on frame", "Flat tire", "Broken light", "Missing bell"]),
            "status": status or random.choice(self.RENTAL_STATUSES),
            "notes": random.choice(["", "Customer will return to different station", "Beginner rider", "Group booking", "Late return expected"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 100))),
        }

    @keyword("Generate Bicycle Repair Job")
    def generate_bicycle_repair_job(self, customer_name=None, bike=None, repair_type=None, days_from_now=None, status=None):
        """Generates a bicycle repair job with diagnosis, parts, labor, VAT and ready date.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``bike`` (default ``None``): Optional bike value; the default or a generated value is used when omitted.
        - ``repair_type`` (default ``None``): Optional repair type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``repair_id``, ``repair_number``, ``customer_name``, ``customer_phone``, ``bike_id``, ``bike_name``, ``bike_type``, ``repair_type``, ``reported_issue``, ``diagnosis``, ``received_date``, ``estimated_ready_date``, ``days_required``, ``completed_date``, ``lines``, ``parts_cost``, ``labor_cost``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``mechanic``, ``status``, ``replacement_bike_provided``, ``warranty_days``, ``notes``.

        Example:
        | ${result}= | Generate Bicycle Repair Job |
        """
        bike = bike or self.generate_bicycle_model()
        repair_type = repair_type or random.choice(self.REPAIR_TYPES)
        if repair_type not in self.REPAIR_TYPES:
            repair_type = random.choice(self.REPAIR_TYPES)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 1, 2, 3, 5, 7]))
        lines = []
        base_charges = {"Flat Tire Fix": (40, 90), "Brake Adjustment": (50, 120), "Gear Tuning": (60, 140), "Chain Replacement": (120, 320), "Wheel Truing": (80, 200), "Full Service": (250, 650), "Bearing Service": (100, 280), "Suspension Service": (180, 450), "E-Bike Diagnostics": (150, 500), "Frame Alignment": (120, 400)}
        low, high = base_charges.get(repair_type, (60, 300))
        parts_cost = round(random.uniform(low, high), 2)
        labor_cost = round(random.uniform(40, 350), 2)
        if random.random() < 0.6:
            lines.append({"description": random.choice(["Brake pads", "Inner tube", "Chain", "Cable set", "Tire", "Wheel rim", "Derailleur hanger", "Battery connector"]), "type": "part", "cost": parts_cost})
        lines.append({"description": repair_type, "type": "labor", "cost": labor_cost})
        subtotal = round(sum(line["cost"] for line in lines), 2)
        vat = round(subtotal * 0.15, 2)
        ready = day + timedelta(days=random.randint(1, 7))
        return {
            "repair_id": f"bj_{secrets.token_hex(4)}",
            "repair_number": f"REP-{day.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "bike_id": bike.get("bike_id"),
            "bike_name": bike.get("name"),
            "bike_type": bike.get("bike_type"),
            "repair_type": repair_type,
            "reported_issue": random.choice(["Not shifting smoothly", "Brakes weak", "Flat tire", "Strange noise", "Routine service", "Battery not charging", "Chain slipping", "Wheel wobble"]),
            "diagnosis": f"{repair_type}: {'parts replacement required' if any(l['type'] == 'part' for l in lines) else 'adjustment and lubrication'}",
            "received_date": day.isoformat(),
            "estimated_ready_date": ready.isoformat(),
            "days_required": (ready - day).days,
            "completed_date": (ready - timedelta(days=random.randint(0, 1))).isoformat() if status in ("completed", "ready") else None,
            "lines": lines,
            "parts_cost": round(sum(l["cost"] for l in lines if l["type"] == "part"), 2),
            "labor_cost": round(sum(l["cost"] for l in lines if l["type"] == "labor"), 2),
            "subtotal": subtotal,
            "discount": round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2),
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "mechanic": self._person(),
            "status": status or random.choice(self.REPAIR_STATUSES),
            "replacement_bike_provided": repair_type == "Full Service" and random.choice([True, False]),
            "warranty_days": random.choice([0, 14, 30, 60, 90]),
            "notes": random.choice(["", "Customer approved parts", "Call before starting", "Check brakes after repair", "Rush job"]),
        }

    @keyword("Generate Bicycle Accessory Order")
    def generate_bicycle_accessory_order(self, customer_name=None, items_count=None, status=None):
        """Generates an accessory order with items, VAT, payment and delivery.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``items``, ``items_count``, ``total_quantity``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``fulfillment``, ``delivery_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bicycle Accessory Order |
        """
        customer_name = customer_name or self._person()
        count = int(items_count) if items_count is not None else random.randint(1, 4)
        lines = []
        subtotal = 0.0
        for name, base_price in random.sample(self.ACCESSORIES, k=min(count, len(self.ACCESSORIES))):
            qty = random.randint(1, 3)
            price = round(base_price * random.uniform(0.9, 1.2), 2)
            line = round(qty * price, 2)
            subtotal += line
            lines.append({"item_name": name, "quantity": qty, "unit_price": price, "line_total": line})
        subtotal = round(subtotal, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        today = date.today()
        return {
            "order_id": f"bao_{secrets.token_hex(5)}",
            "order_number": f"ACC-{today.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "items": lines,
            "items_count": len(lines),
            "total_quantity": sum(l["quantity"] for l in lines),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "pending"]),
            "fulfillment": random.choice(["Store pickup", "Home delivery", "Installation at workshop"]),
            "delivery_date": (today + timedelta(days=random.choice([0, 1, 2, 3, 5]))).isoformat(),
            "status": status or random.choice(["new", "confirmed", "packed", "shipped", "delivered", "delivered", "cancelled", "returned"]),
            "notes": random.choice(["", "Install lights before pickup", "Gift wrapping", "Include spare tube"]),
        }

    @keyword("Generate Bicycle Maintenance Record")
    def generate_bicycle_maintenance_record(self, bike=None, maintenance_type=None, service_date=None, mechanic_name=None):
        """Generates a maintenance record with checklist, findings, cost and next service.

        Arguments:
        - ``bike`` (default ``None``): Optional bike value; the default or a generated value is used when omitted.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``service_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``mechanic_name`` (default ``None``): Optional mechanic name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``maintenance_number``, ``bike_id``, ``bike_name``, ``bike_type``, ``maintenance_type``, ``service_date``, ``odometer_km``, ``hours_ridden``, ``mechanic_name``, ``checks``, ``checks_count``, ``issues_found``, ``parts_replaced``, ``labor_minutes``, ``cost``, ``currency``, ``test_ride_done``, ``next_service_date``, ``next_service_km``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bicycle Maintenance Record |
        """
        bike = bike or self.generate_bicycle_model()
        maintenance_type = maintenance_type or random.choice(self.MAINTENANCE_TYPES)
        if maintenance_type not in self.MAINTENANCE_TYPES:
            maintenance_type = random.choice(self.MAINTENANCE_TYPES)
        day = date.fromisoformat(str(service_date)[:10]) if service_date else date.today() - timedelta(days=random.randint(0, 60))
        items = random.sample(["Tire pressure", "Brake pads", "Chain tension", "Gears shifting", "Wheel alignment", "Bolts tightened", "Lights working", "Battery health"], k=random.randint(3, 6))
        checks = [{"check": item, "passed": random.choice([True, True, True, False]), "notes": random.choice(["", "OK", "Adjusted", "Replaced", "Monitor"])} for item in items]
        cost = round(random.uniform(0, 450), 2)
        next_days = random.choice([30, 60, 90, 180])
        return {
            "maintenance_id": f"bmt_{secrets.token_hex(4)}",
            "maintenance_number": f"MT-{day.year}-{random.randint(1000, 9999)}",
            "bike_id": bike.get("bike_id"),
            "bike_name": bike.get("name"),
            "bike_type": bike.get("bike_type"),
            "maintenance_type": maintenance_type,
            "service_date": day.isoformat(),
            "odometer_km": round(random.uniform(0, 12000), 1),
            "hours_ridden": round(random.uniform(0, 900), 1),
            "mechanic_name": mechanic_name or self._person(),
            "checks": checks,
            "checks_count": len(checks),
            "issues_found": [f"{c['check']}: {c['notes']}" for c in checks if not c["passed"] or c["notes"] in ("Replaced", "Monitor")],
            "parts_replaced": random.sample(["Brake pads", "Chain", "Tire", "Inner tube", "Cables", "Grips", "Battery", "None"], k=random.randint(1, 2)),
            "labor_minutes": random.randint(10, 180),
            "cost": cost,
            "currency": "SAR",
            "test_ride_done": random.choice([True, True, False]),
            "next_service_date": (day + timedelta(days=next_days)).isoformat(),
            "next_service_km": int(round(random.uniform(0, 12000), 1) + random.choice([200, 500, 1000])),
            "status": random.choice(["completed", "completed", "completed", "scheduled", "overdue"]),
            "notes": random.choice(["", "Bike in good condition", "Recommend replacing tire soon", "Battery health 82%", "Smooth shifting"]),
        }
