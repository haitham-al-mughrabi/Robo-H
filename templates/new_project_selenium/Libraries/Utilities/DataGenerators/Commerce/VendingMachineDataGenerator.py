import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class VendingMachineDataGenerator:
    """
    Robot Framework library for vending-machine test data: machines, products,
    planograms, restock routes, transactions, maintenance and refill records.

    Examples:
    | ${machine}= | Generate Vending Machine | location_type="Mall" |
    | ${product}= | Generate Vending Product | category="Drinks" |
    | ${txn}= | Generate Vending Transaction | machine=${machine} | product=${product} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MACHINE_TYPES = ["Snack & Drink", "Drinks Only", "Coffee", "Healthy Snacks", "Full Service", "Ice Cream", "Personal Care", "Electronics", "Fresh Food", "Combo"]
    LOCATION_TYPES = ["Mall", "Office", "School", "University", "Hospital", "Airport", "Factory", "Gym", "Hotel", "Public Park", "Train Station"]
    PRODUCT_CATEGORIES = ["Snacks", "Drinks", "Coffee", "Healthy", "Candy", "Electronics", "Personal Care", "Ice Cream", "Fresh Food"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "STC Pay", "Cash", "Coins", "Loyalty Card", "QR Wallet"]
    MACHINE_STATUSES = ["online", "online", "online", "offline", "maintenance", "out_of_stock", "temperature_warning", "payment_fault"]
    TRANSACTION_STATUSES = ["completed", "completed", "completed", "completed", "pending", "failed", "refunded", "reversed"]
    ISSUES = ["Bill jam", "Coin mechanism jam", "Compressor not cooling", "Card reader offline", "Display not working", "Delivery coil jam", "Door sensor alarm", "Power failure", "Water leak", "Touch screen unresponsive"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    PRODUCTS = [
        ("Water 500ml", "Drinks", 3.0), ("Cola Can", "Drinks", 5.0), ("Orange Juice", "Drinks", 7.0), ("Iced Coffee", "Coffee", 10.0),
        ("Arabica Coffee", "Coffee", 12.0), ("Chips Salt", "Snacks", 4.0), ("Chocolate Bar", "Candy", 6.0), ("Protein Bar", "Healthy", 9.0),
        ("Mixed Nuts", "Healthy", 12.0), ("Dates Pack", "Healthy", 8.0), ("Gum", "Candy", 2.0), ("Energy Drink", "Drinks", 8.0),
        ("Earphones", "Electronics", 45.0), ("Phone Charger", "Electronics", 65.0), ("Mini Ice Cream", "Ice Cream", 7.0), ("Sandwich", "Fresh Food", 15.0),
    ]
    VEHICLES = ["Van 1", "Van 2", "Pickup 1", "Truck 1"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(VendingMachineDataGenerator.FIRST_NAMES)} {random.choice(VendingMachineDataGenerator.LAST_NAMES)}"

    @keyword("Get Vending Machine Types")
    def get_vending_machine_types(self):
        """Returns supported vending machine types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Vending Machine Types |
        """
        return list(self.MACHINE_TYPES)

    @keyword("Get Vending Product Categories")
    def get_vending_product_categories(self):
        """Returns supported vending product categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Vending Product Categories |
        """
        return list(self.PRODUCT_CATEGORIES)

    @keyword("Generate Vending Machine")
    def generate_vending_machine(self, code=None, machine_type=None, location_type=None, city=None, status=None):
        """Generates a vending machine with location, capacity, payment options and telemetry.

        Arguments:
        - ``code`` (default ``None``): Optional code value; the default or a generated value is used when omitted.
        - ``machine_type`` (default ``None``): Optional machine type override; a realistic value is chosen when omitted.
        - ``location_type`` (default ``None``): Optional bin location type override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``machine_id``, ``machine_code``, ``machine_type``, ``model``, ``serial_number``, ``manufacturer``, ``location_type``, ``location_name``, ``city``, ``address``, ``floor``, ``latitude``, ``longitude``, ``rows``, ``columns``, ``capacity_slots``, ``capacity_units``, ``occupied_slots``, ``payment_methods``, ``has_card_reader``, ``has_cash_acceptor``, ``has_touchscreen``, ``has_telemetry``, ``temperature_c``, ``temperature_zone``, ``power_consumption_kwh_day``, ``sales_today``, ``sales_month``, ``currency``, ``last_restock_date``, ``next_restock_due``, ``last_service_date``, ``next_service_due``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Vending Machine |
        """
        machine_type = machine_type or random.choice(self.MACHINE_TYPES)
        if machine_type not in self.MACHINE_TYPES:
            raise ValueError(f"Unsupported machine_type '{machine_type}'")
        location_type = location_type or random.choice(self.LOCATION_TYPES)
        city = city or random.choice(self.CITIES)
        rows = random.randint(4, 8)
        cols = random.randint(4, 8)
        slots = rows * cols
        telemetry = random.choice([True, True, False])
        return {
            "machine_id": f"vm_{secrets.token_hex(4)}",
            "machine_code": code or f"VM-{city[:3].upper()}-{random.randint(100, 999)}",
            "machine_type": machine_type,
            "model": random.choice(["VendPro 6000", "Selecta Flex", "SmartVend X", "Nayax 400", "Crane 167", "AMI Insight"]),
            "serial_number": f"SN{secrets.token_hex(5).upper()}",
            "manufacturer": random.choice(["Crane", "Selecta", "SandenVendo", "Azkoyen", "Evoca", "Jofemar"]),
            "location_type": location_type,
            "location_name": f"{random.choice(['Al Noor Mall', 'Riyadh Business Tower', 'King Fahd Hospital', 'University Campus', 'Gym Pro', 'Airport Terminal'])}",
            "city": city,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "floor": random.choice(["Ground Floor", "1st Floor", "2nd Floor", "Basement", "Food Court", "Main Lobby"]),
            "latitude": round(random.uniform(18.0, 30.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "rows": rows,
            "columns": cols,
            "capacity_slots": slots,
            "capacity_units": slots * random.randint(5, 12),
            "occupied_slots": random.randint(0, slots),
            "payment_methods": random.sample(self.PAYMENT_METHODS, k=random.randint(2, 5)),
            "has_card_reader": random.choice([True, True, True, False]),
            "has_cash_acceptor": random.choice([True, True, False]),
            "has_touchscreen": random.choice([True, True, False]),
            "has_telemetry": telemetry,
            "temperature_c": round(random.uniform(2.0, 8.0), 1) if machine_type in ("Drinks Only", "Fresh Food", "Ice Cream", "Combo") else round(random.uniform(18.0, 26.0), 1),
            "temperature_zone": random.choice(["ambient", "chilled", "frozen"]) if machine_type != "Coffee" else "hot",
            "power_consumption_kwh_day": round(random.uniform(2.0, 18.0), 2),
            "sales_today": round(random.uniform(0, 2500), 2),
            "sales_month": round(random.uniform(1000, 60000), 2),
            "currency": "SAR",
            "last_restock_date": (date.today() - timedelta(days=random.randint(0, 14))).isoformat(),
            "next_restock_due": (date.today() + timedelta(days=random.randint(0, 5))).isoformat(),
            "last_service_date": (date.today() - timedelta(days=random.randint(0, 90))).isoformat(),
            "next_service_due": (date.today() + timedelta(days=random.randint(1, 60))).isoformat(),
            "status": status or random.choice(self.MACHINE_STATUSES),
            "notes": random.choice(["", "Near elevator", "High foot traffic", "Needs better lighting", "Under promotion contract"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 700))),
        }

    @keyword("Generate Vending Product")
    def generate_vending_product(self, name=None, category=None, price=None, stock_quantity=None):
        """Generates a vending product with SKU, pricing, expiry, temperature zone and stock.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``stock_quantity`` (default ``None``): Optional stock quantity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``name``, ``category``, ``brand``, ``size``, ``price``, ``cost``, ``currency``, ``temperature_zone``, ``shelf_life_days``, ``expiry_date``, ``barcode``, ``slot_width_cm``, ``slot_height_cm``, ``stock_quantity``, ``reorder_level``, ``reorder_needed``, ``age_restricted``, ``healthy_option``, ``halal``, ``supplier``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Vending Product |
        """
        if name:
            found = next((p for p in self.PRODUCTS if name.lower() in p[0].lower()), None)
            prod_name, prod_category, base = found or (name, category or random.choice(self.PRODUCT_CATEGORIES), random.uniform(3, 60))
        elif category:
            pool = [p for p in self.PRODUCTS if p[1].lower() == str(category).lower()] or self.PRODUCTS
            prod_name, prod_category, base = random.choice(pool)
        else:
            prod_name, prod_category, base = random.choice(self.PRODUCTS)
        price_value = round(float(price), 2) if price is not None else round(base * random.uniform(0.95, 1.25), 2)
        stock = int(stock_quantity) if stock_quantity is not None else random.randint(0, 200)
        return {
            "product_id": f"vp_{secrets.token_hex(4)}",
            "sku": f"VND-{random.randint(10000, 99999)}",
            "name": prod_name,
            "category": prod_category,
            "brand": random.choice(["Al Noor", "Gulf Fresh", "Saudi Snacks", "Nature's Best", "Daily Care", "TechMini", "Local Brand"]),
            "size": random.choice(["150ml", "250ml", "330ml", "500ml", "40g", "80g", "100g", "200g", "1 piece"]),
            "price": price_value,
            "cost": round(price_value * random.uniform(0.4, 0.68), 2),
            "currency": "SAR",
            "temperature_zone": "frozen" if prod_category == "Ice Cream" else ("chilled" if prod_category in ("Drinks", "Fresh Food") else "ambient"),
            "shelf_life_days": random.choice([1, 3, 7, 14, 30, 90, 180, 365, 730]),
            "expiry_date": (date.today() + timedelta(days=random.randint(2, 400))).isoformat(),
            "barcode": f"{random.randint(6000000000000, 6999999999999)}",
            "slot_width_cm": random.choice([5, 6, 7, 8, 10]),
            "slot_height_cm": random.choice([8, 10, 12, 15, 20]),
            "stock_quantity": stock,
            "reorder_level": random.choice([5, 10, 15, 20]),
            "reorder_needed": stock <= 10,
            "age_restricted": prod_category in ("Electronics",) or random.choice([False, False, False, True]),
            "healthy_option": prod_category == "Healthy",
            "halal": True,
            "supplier": random.choice(["Saudi Vending Supply", "Gulf Distribution", "Local Bakery", "Imported Snacks", "Healthy Foods Co."]),
            "status": "out_of_stock" if stock == 0 else random.choice(["active", "active", "active", "promotion", "discontinued"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 300))),
        }

    @keyword("Generate Planogram")
    def generate_planogram(self, machine=None, rows=None, columns=None, fill_percent=None):
        """Generates a machine planogram mapping products, slots, stock and thresholds.

        Arguments:
        - ``machine`` (default ``None``): Optional machine value; the default or a generated value is used when omitted.
        - ``rows`` (default ``None``): Row data or row index list.
        - ``columns`` (default ``None``): Optional columns value; the default or a generated value is used when omitted.
        - ``fill_percent`` (default ``None``): Optional fill percent value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``planogram_id``, ``planogram_code``, ``machine_id``, ``machine_code``, ``machine_type``, ``version``, ``rows``, ``columns``, ``total_slots``, ``slots_filled``, ``slots_empty``, ``slots``, ``total_stock_units``, ``total_stock_value``, ``currency``, ``max_temperature_c``, ``planogram_type``, ``effective_from``, ``status``, ``created_by``.

        Example:
        | ${result}= | Generate Planogram |
        """
        machine = machine or self.generate_vending_machine()
        row_count = int(rows) if rows is not None else int(machine.get("rows", 5))
        col_count = int(columns) if columns is not None else int(machine.get("columns", 6))
        slots = []
        for row in range(1, row_count + 1):
            for col in range(1, col_count + 1):
                if random.random() * 100 > (float(fill_percent) if fill_percent is not None else 85):
                    continue
                capacity = random.choice([5, 6, 8, 10, 12])
                stock = random.randint(0, capacity)
                product = self.generate_vending_product()
                slots.append({
                    "slot_code": f"{row}{col}",
                    "row": row,
                    "column": col,
                    "product_id": product["product_id"],
                    "product_name": product["name"],
                    "category": product["category"],
                    "price": product["price"],
                    "capacity": capacity,
                    "current_stock": stock,
                    "par_level": max(1, capacity - 2),
                    "reorder_threshold": random.choice([1, 2, 3]),
                    "coil_number": f"C-{row * col_count + col:02d}",
                    "selection_code": f"{random.choice('ABCDEFGH')}{row}{col}",
                    "status": "empty" if stock == 0 else ("low_stock" if stock <= 2 else "ok"),
                })
        return {
            "planogram_id": f"pln_{secrets.token_hex(4)}",
            "planogram_code": f"PG-{random.randint(1000, 9999)}",
            "machine_id": machine.get("machine_id"),
            "machine_code": machine.get("machine_code"),
            "machine_type": machine.get("machine_type"),
            "version": f"{random.randint(1, 4)}.{random.randint(0, 5)}",
            "rows": row_count,
            "columns": col_count,
            "total_slots": row_count * col_count,
            "slots_filled": len(slots),
            "slots_empty": row_count * col_count - len(slots),
            "slots": slots,
            "total_stock_units": sum(slot["current_stock"] for slot in slots),
            "total_stock_value": round(sum(slot["current_stock"] * slot["price"] for slot in slots), 2),
            "currency": "SAR",
            "max_temperature_c": random.choice([4, 6, 8, 25]) if machine.get("temperature_zone") in ("chilled", "frozen") else 25,
            "planogram_type": random.choice(["Standard", "Seasonal", "Promotion", "Healthy", "Premium"]),
            "effective_from": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "status": random.choice(["active", "active", "draft", "pending_approval", "archived"]),
            "created_by": self._person(),
        }

    @keyword("Generate Restock Route")
    def generate_restock_route(self, route_date=None, stops_count=None, driver_name=None, status=None):
        """Generates a vending restock route with stops, refill quantities, time and status.

        Arguments:
        - ``route_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``stops_count`` (default ``None``): Optional number of stops items; randomized when omitted.
        - ``driver_name`` (default ``None``): Optional driver name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``route_id``, ``route_number``, ``route_date``, ``driver_name``, ``driver_phone``, ``vehicle``, ``cities``, ``stops_planned``, ``stops_completed``, ``stops``, ``start_time``, ``planned_end_time``, ``distance_km``, ``fuel_cost``, ``total_refill_value``, ``currency``, ``cash_collected``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Restock Route |
        """
        day = date.fromisoformat(str(route_date)[:10]) if route_date else date.today() + timedelta(days=random.choice([0, 0, 1, 2, 3]))
        count = int(stops_count) if stops_count is not None else random.randint(3, 10)
        driver = driver_name or self._person()
        cities = random.sample(self.CITIES, k=min(len(self.CITIES), random.choice([1, 1, 2])))
        stops = []
        total_value = 0.0
        for index in range(count):
            machine = self.generate_vending_machine(city=random.choice(cities))
            refill_slots = random.randint(2, 12)
            units = refill_slots * random.randint(3, 8)
            value = round(units * random.uniform(3, 18), 2)
            total_value += value
            stops.append({
                "stop_number": index + 1,
                "machine_id": machine["machine_id"],
                "machine_code": machine["machine_code"],
                "location_name": machine["location_name"],
                "address": machine["address"],
                "city": machine["city"],
                "priority": random.choice(["normal", "normal", "high", "low"]),
                "slots_to_refill": refill_slots,
                "units_to_refill": units,
                "expected_value": value,
                "eta": f"{random.randint(8, 17):02d}:{random.choice(['00', '15', '30', '45'])}",
                "completed": random.choice([True, True, False]),
                "service_minutes": random.randint(5, 25),
                "notes": random.choice(["", "Check card reader", "Bring extra water", "Collect cash box", "Temperature check"]),
            })
        start_hour = random.randint(7, 11)
        duration = sum(stop["service_minutes"] for stop in stops) + count * random.randint(5, 15)
        end_hour = start_hour + max(1, duration // 60)
        return {
            "route_id": f"rte_{secrets.token_hex(4)}",
            "route_number": f"RR-{day.year}-{random.randint(100, 999)}",
            "route_date": day.isoformat(),
            "driver_name": driver,
            "driver_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "vehicle": random.choice(self.VEHICLES),
            "cities": cities,
            "stops_planned": len(stops),
            "stops_completed": sum(1 for stop in stops if stop["completed"]),
            "stops": stops,
            "start_time": f"{start_hour:02d}:00",
            "planned_end_time": f"{min(23, end_hour):02d}:00",
            "distance_km": round(random.uniform(10, 160), 1),
            "fuel_cost": round(random.uniform(20, 220), 2),
            "total_refill_value": round(total_value, 2),
            "currency": "SAR",
            "cash_collected": round(random.uniform(0, 3500), 2),
            "status": status or random.choice(["planned", "planned", "in_progress", "completed", "completed", "delayed", "cancelled"]),
            "notes": random.choice(["", "Mall permits required", "Collect machine keys", "Check expired items first", "New machine added to route"]),
        }

    @keyword("Generate Vending Transaction")
    def generate_vending_transaction(self, machine=None, product=None, payment_method=None, status=None, quantity=None):
        """Generates a vending sale transaction with slot, payment, status and timestamp.

        Arguments:
        - ``machine`` (default ``None``): Optional machine value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``payment_method`` (default ``None``): Optional payment method value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.

        Returns:
        Dictionary with keys: ``transaction_id``, ``transaction_ref``, ``machine_id``, ``machine_code``, ``location_name``, ``city``, ``product_id``, ``product_name``, ``category``, ``slot_code``, ``selection_code``, ``quantity``, ``unit_price``, ``total``, ``payment_method``, ``amount_tendered``, ``change_amount``, ``currency``, ``status``, ``failure_reason``, ``refund_amount``, ``loyalty_points``, ``temperature_at_sale_c``, ``remote``, ``transaction_time``, ``created_at``.

        Example:
        | ${result}= | Generate Vending Transaction |
        """
        machine = machine or self.generate_vending_machine()
        product = product or self.generate_vending_product()
        payment_method = payment_method or random.choice(machine.get("payment_methods", self.PAYMENT_METHODS))
        status = status or random.choice(self.TRANSACTION_STATUSES)
        qty = int(quantity) if quantity is not None else 1
        unit = float(product.get("price", 5))
        total = round(unit * qty, 2)
        now = self._now() - timedelta(minutes=random.randint(1, 1440))
        return {
            "transaction_id": f"vtx_{secrets.token_hex(5)}",
            "transaction_ref": f"TRX-{random.randint(100000000, 999999999)}",
            "machine_id": machine.get("machine_id"),
            "machine_code": machine.get("machine_code"),
            "location_name": machine.get("location_name"),
            "city": machine.get("city"),
            "product_id": product.get("product_id"),
            "product_name": product.get("name"),
            "category": product.get("category"),
            "slot_code": f"{random.randint(1, 8)}{random.randint(1, 8)}",
            "selection_code": f"{random.choice('ABCDEFGH')}{random.randint(1, 8)}{random.randint(1, 8)}",
            "quantity": qty,
            "unit_price": unit,
            "total": total,
            "payment_method": payment_method,
            "amount_tendered": round(total + (random.choice([0, 0, 0, 1, 5]) if payment_method == "Cash" else 0), 2),
            "change_amount": round(random.choice([0, 0, 0, 1, 5]), 2) if payment_method == "Cash" else 0.0,
            "currency": "SAR",
            "status": status,
            "failure_reason": random.choice(["Item stuck", "Payment declined", "Machine offline", "Price mismatch", "Timeout"]) if status in ("failed", "reversed") else None,
            "refund_amount": total if status == "refunded" else 0.0,
            "loyalty_points": int(total // 5),
            "temperature_at_sale_c": machine.get("temperature_c"),
            "remote": random.choice([True, True, False]),
            "transaction_time": self._iso(now),
            "created_at": self._iso(now),
        }

    @keyword("Generate Vending Machine Maintenance")
    def generate_vending_machine_maintenance(self, machine=None, issue=None, priority=None, status=None, technician_name=None):
        """Generates a vending maintenance ticket with issue, schedule, parts and cost.

        Arguments:
        - ``machine`` (default ``None``): Optional machine value; the default or a generated value is used when omitted.
        - ``issue`` (default ``None``): Optional issue description override.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``technician_name`` (default ``None``): Optional technician name override.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``ticket_number``, ``machine_id``, ``machine_code``, ``location_name``, ``city``, ``issue``, ``description``, ``priority``, ``reported_at``, ``assigned_technician``, ``scheduled_at``, ``resolved_at``, ``downtime_hours``, ``parts_replaced``, ``labor_cost``, ``parts_cost``, ``total_cost``, ``currency``, ``machine_offline``, ``customer_complaint``, ``warranty_claim``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Vending Machine Maintenance |
        """
        machine = machine or self.generate_vending_machine()
        issue = issue or random.choice(self.ISSUES)
        priority = priority or random.choice(["low", "normal", "normal", "high", "urgent"])
        reported = self._now() - timedelta(hours=random.randint(1, 48))
        scheduled = reported + timedelta(hours=random.randint(2, 48))
        resolved = scheduled + timedelta(hours=random.randint(1, 12)) if random.random() < 0.5 else None
        status = status or random.choice(["open", "assigned", "in_progress", "resolved", "resolved", "waiting_parts", "cancelled"])
        labor = round(random.uniform(40, 350), 2)
        parts = round(random.uniform(0, 1800), 2) if issue not in ("Bill jam", "Coin mechanism jam") else round(random.uniform(0, 100), 2)
        return {
            "maintenance_id": f"vmm_{secrets.token_hex(4)}",
            "ticket_number": f"MT-{reported.year}-{random.randint(10000, 99999)}",
            "machine_id": machine.get("machine_id"),
            "machine_code": machine.get("machine_code"),
            "location_name": machine.get("location_name"),
            "city": machine.get("city"),
            "issue": issue,
            "description": f"{issue} reported at {machine.get('location_name')}",
            "priority": priority,
            "reported_at": self._iso(reported),
            "assigned_technician": technician_name or self._person(),
            "scheduled_at": self._iso(scheduled),
            "resolved_at": self._iso(resolved) if resolved else None,
            "downtime_hours": round(max(0, ((resolved or self._now()) - reported).total_seconds() / 3600.0), 1),
            "parts_replaced": random.sample(["Bill validator", "Coin acceptor", "Cooling fan", "Compressor relay", "Door switch", "Touchscreen", "Delivery motor", "Power supply", "Display board"], k=random.randint(0, 3)) if parts > 0 else [],
            "labor_cost": labor,
            "parts_cost": parts,
            "total_cost": round(labor + parts, 2),
            "currency": "SAR",
            "machine_offline": issue in ("Power failure", "Compressor not cooling", "Card reader offline") or random.choice([False, False]),
            "customer_complaint": random.choice([False, False, False, True]),
            "warranty_claim": random.choice([False, False, True]),
            "status": status,
            "notes": random.choice(["", "Replace part next visit", "Temporary fix applied", "Needs full inspection", "Machine back online"]),
            "created_at": self._iso(reported),
        }

    @keyword("Generate Vending Inventory Refill")
    def generate_vending_inventory_refill(self, machine=None, refill_date=None, slots_refilled=None, status=None):
        """Generates an inventory refill record with products added, spoilage and value.

        Arguments:
        - ``machine`` (default ``None``): Optional machine value; the default or a generated value is used when omitted.
        - ``refill_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``slots_refilled`` (default ``None``): Optional slots refilled value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``refill_id``, ``refill_number``, ``machine_id``, ``machine_code``, ``location_name``, ``city``, ``refill_date``, ``refill_time``, ``restocked_by``, ``slots_refilled``, ``lines``, ``total_units_added``, ``total_value_added``, ``expired_units_removed``, ``cash_collected``, ``temperature_before_c``, ``temperature_after_c``, ``cleanliness_check``, ``spoilage_cost``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Vending Inventory Refill |
        """
        machine = machine or self.generate_vending_machine()
        day = date.fromisoformat(str(refill_date)[:10]) if refill_date else date.today()
        slots_count = int(slots_refilled) if slots_refilled is not None else random.randint(2, 20)
        lines = []
        total_units = 0
        total_value = 0.0
        for index in range(slots_count):
            product = self.generate_vending_product()
            added = random.randint(1, 8)
            value = round(added * float(product["price"]), 2)
            total_units += added
            total_value += value
            lines.append({
                "slot_code": f"{random.randint(1, 8)}{(index % 8) + 1}",
                "product_id": product["product_id"],
                "product_name": product["name"],
                "quantity_added": added,
                "unit_cost": product["cost"],
                "sale_price": product["price"],
                "line_value": value,
                "expiry_date": product["expiry_date"],
                "removed_expired": random.randint(0, 2),
            })
        return {
            "refill_id": f"vrf_{secrets.token_hex(5)}",
            "refill_number": f"RF-{day.year}-{random.randint(10000, 99999)}",
            "machine_id": machine.get("machine_id"),
            "machine_code": machine.get("machine_code"),
            "location_name": machine.get("location_name"),
            "city": machine.get("city"),
            "refill_date": day.isoformat(),
            "refill_time": f"{random.randint(7, 18):02d}:{random.choice(['00', '15', '30', '45'])}",
            "restocked_by": self._person(),
            "slots_refilled": len(lines),
            "lines": lines,
            "total_units_added": total_units,
            "total_value_added": round(total_value, 2),
            "expired_units_removed": sum(line["removed_expired"] for line in lines),
            "cash_collected": round(random.uniform(0, 4500), 2),
            "temperature_before_c": machine.get("temperature_c", 20),
            "temperature_after_c": round(random.uniform(2.0, 8.0), 1) if machine.get("temperature_zone") in ("chilled", "frozen") else machine.get("temperature_c", 20),
            "cleanliness_check": random.choice(["passed", "passed", "needs_cleaning"]),
            "spoilage_cost": round(random.uniform(0, 120), 2),
            "currency": "SAR",
            "status": status or random.choice(["completed", "completed", "completed", "partial", "failed", "pending"]),
            "notes": random.choice(["", "Machine cleaned", "Expired items removed", "Customer reported jam", "Price labels updated"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 12))),
        }

    @keyword("Generate Vending Sales Report")
    def generate_vending_sales_report(self, machine=None, period_days=None, report_date=None):
        """Generates a machine sales report with revenue, units, top products and payment mix.

        Arguments:
        - ``machine`` (default ``None``): Optional machine value; the default or a generated value is used when omitted.
        - ``period_days`` (default ``None``): Optional number of days covered by the report.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``machine_id``, ``machine_code``, ``machine_type``, ``location_name``, ``city``, ``period_start``, ``period_end``, ``period_days``, ``transactions_total``, ``transactions_completed``, ``transactions_failed``, ``units_sold``, ``gross_revenue``, ``refunds``, ``net_revenue``, ``average_transaction_value``, ``currency``, ``revenue_by_category``, ``top_products``, ``payment_mix``, ``out_of_stock_events``, ``refill_events``, ``uptime_percent``, ``power_consumption_kwh``, ``restock_recommended``, ``underperforming_skus``, ``status``.

        Example:
        | ${result}= | Generate Vending Sales Report |
        """
        machine = machine or self.generate_vending_machine()
        days = int(period_days) if period_days is not None else random.choice([1, 7, 30, 90])
        end = date.fromisoformat(str(report_date)[:10]) if report_date else date.today()
        start = end - timedelta(days=max(1, days))
        transactions_total = random.randint(days * 5, days * 80)
        avg_ticket = round(random.uniform(4, 22), 2)
        revenue = round(transactions_total * avg_ticket, 2)
        categories = random.sample(self.PRODUCT_CATEGORIES, k=random.randint(3, 5))
        cat_revenue = {}
        remaining = revenue
        for index, category in enumerate(categories):
            if index == len(categories) - 1:
                amount = round(max(0, remaining), 2)
            else:
                share = random.uniform(0.1, 0.4)
                amount = round(revenue * share, 2)
                remaining -= amount
            cat_revenue[category] = max(0.0, amount)
        top_products = []
        for name, category, base in random.sample(self.PRODUCTS, k=min(5, len(self.PRODUCTS))):
            units = random.randint(1, max(2, transactions_total // 3))
            top_products.append({"product_name": name, "category": category, "units_sold": units, "revenue": round(units * base, 2), "share_percent": round(units * 100.0 / max(1, transactions_total), 1)})
        top_products.sort(key=lambda item: item["revenue"], reverse=True)
        return {
            "report_id": f"vsr_{secrets.token_hex(4)}",
            "report_number": f"SR-{end.year}-{random.randint(1000, 9999)}",
            "machine_id": machine.get("machine_id"),
            "machine_code": machine.get("machine_code"),
            "machine_type": machine.get("machine_type"),
            "location_name": machine.get("location_name"),
            "city": machine.get("city"),
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "period_days": days,
            "transactions_total": transactions_total,
            "transactions_completed": int(transactions_total * random.uniform(0.9, 0.99)),
            "transactions_failed": int(transactions_total * random.uniform(0.01, 0.08)),
            "units_sold": int(transactions_total * random.uniform(1.0, 1.4)),
            "gross_revenue": revenue,
            "refunds": round(revenue * random.uniform(0.0, 0.02), 2),
            "net_revenue": round(revenue * random.uniform(0.97, 1.0), 2),
            "average_transaction_value": avg_ticket,
            "currency": "SAR",
            "revenue_by_category": cat_revenue,
            "top_products": top_products,
            "payment_mix": {method: round(random.uniform(0, 100), 1) for method in random.sample(machine.get("payment_methods", self.PAYMENT_METHODS), k=min(3, len(machine.get("payment_methods", self.PAYMENT_METHODS))))},
            "out_of_stock_events": random.randint(0, days * 2),
            "refill_events": max(1, days // random.choice([1, 2, 3, 7])),
            "uptime_percent": round(random.uniform(88, 100), 1),
            "power_consumption_kwh": round(days * float(machine.get("power_consumption_kwh_day", 8)), 1),
            "restock_recommended": random.choice([True, False]),
            "underperforming_skus": random.sample([p[0] for p in self.PRODUCTS], k=min(len([p[0] for p in self.PRODUCTS]), random.randint(0, 3))),
            "status": random.choice(["final", "final", "preliminary"]),
        }
