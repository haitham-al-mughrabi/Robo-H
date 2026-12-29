import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ButcherShopDataGenerator:
    """
    Robot Framework library for butcher-shop test data: shops, butchers,
    customers, meat products, orders, deliveries, suppliers, meat box
    subscriptions, quality inspections and invoices.

    Generators are dynamic, derive product prices, margins, order weights,
    subscription totals, inspection grades and invoice totals from linked
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${shop}= | Generate Butcher Shop | city=Riyadh |
    | ${product}= | Generate Meat Product | weight_kg=2 | price_per_kg=55 |
    | ${order}= | Generate Meat Order | quantity_kg=3 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MEAT_TYPES = ["Beef", "Lamb", "Chicken", "Camel", "Goat", "Turkey", "Duck", "Veal"]
    CUT_TYPES = ["Steak", "Roast", "Minced", "Cubes", "Chops", "Ribs", "Whole", "Fillet", "Breast", "Thigh", "Sausage", "Burger Patty", "Shank", "Brisket"]
    PREPARATIONS = ["Fresh", "Mince", "Cubes", "Butterfly", "Rolled", "Trimmed", "Marinated", "Skewered", "Sliced"]
    PLANS = {"Weekly Meat Box": 320.0, "Family Grill Box": 550.0, "Premium Cuts Box": 780.0, "Chicken Lovers Box": 260.0, "Mixed Butcher Box": 420.0, "Monthly Bulk Box": 1400.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SHOP_NAMES = ["Fresh Cut Butchery", "Premium Meats", "Al Noor Butcher", "Prime Cut", "Desert Meat House", "Butcher & Grill", "Royal Cuts", "Daily Butcher"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ButcherShopDataGenerator.FIRST_NAMES)} {random.choice(ButcherShopDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 14)))

    @keyword("Get Butcher Shop Meat Types")
    def get_butcher_shop_meat_types(self):
        """Returns supported butcher shop meat types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Butcher Shop Meat Types |
        """
        return list(self.MEAT_TYPES)

    @keyword("Get Butcher Shop Cut Types")
    def get_butcher_shop_cut_types(self):
        """Returns supported butcher shop cut types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Butcher Shop Cut Types |
        """
        return list(self.CUT_TYPES)

    @keyword("Generate Butcher Shop")
    def generate_butcher_shop(self, name=None, city=None, status=None, overrides=None):
        """Generates a butcher shop with counters, cold rooms, butchers, services, prices and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``head_butcher``, ``shop_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``cold_rooms_count``, ``prep_counters``, ``butchers_count``, ``staff_count``, ``meat_types``, ``cut_types``, ``preparations``, ``origins``, ``halal_certified``, ``custom_cutting``, ``grinding_service``, ``marination_service``, ``vacuum_packing``, ``delivery_service``, ``meat_boxes``, ``grill_ready``, ``aging_room``, ``haccp``, ``cold_chain_monitored``, ``delivery_radius_km``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butcher Shop |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SHOP_NAMES)} {city}"
        record = {
            "shop_id": f"butc_{secrets.token_hex(4)}",
            "shop_code": f"BUT-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "head_butcher": self._person(),
            "shop_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"orders_{secrets.token_hex(3)}@butcher.example.sa",
            "website": f"https://www.butcher_{secrets.token_hex(2)}.example.sa",
            "branches_count": random.randint(1, 20),
            "cold_rooms_count": random.randint(1, 10),
            "prep_counters": random.randint(1, 8),
            "butchers_count": random.randint(2, 30),
            "staff_count": random.randint(5, 80),
            "meat_types": random.sample(self.MEAT_TYPES, k=random.randint(4, 8)),
            "cut_types": random.sample(self.CUT_TYPES, k=random.randint(6, 12)),
            "preparations": random.sample(self.PREPARATIONS, k=random.randint(4, 8)),
            "origins": random.sample(["Saudi", "Australia", "New Zealand", "Brazil", "India", "Local Farm", "Imported"], k=random.randint(2, 4)),
            "halal_certified": True,
            "custom_cutting": random.choice([True, True, True]),
            "grinding_service": random.choice([True, True, False]),
            "marination_service": random.choice([True, True, False]),
            "vacuum_packing": random.choice([True, True, False]),
            "delivery_service": random.choice([True, True, False]),
            "meat_boxes": random.choice([True, True, False]),
            "grill_ready": random.choice([True, False]),
            "aging_room": random.choice([True, False]),
            "haccp": random.choice([True, True, False]),
            "cold_chain_monitored": True,
            "delivery_radius_km": random.randint(3, 60),
            "opening_hours": random.choice(["07:00-23:00", "08:00-22:00", "06:00-00:00", "24 hours"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1300),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "cutting", "maintenance", "closed"]),
            "notes": random.choice(["", "Halal certified", "Custom cutting", "Vacuum packing", "Grill-ready cuts"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butcher")
    def generate_butcher(self, shop=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a butcher with specialty, certifications, experience, languages and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``butcher_id``, ``butcher_code``, ``shop_id``, ``shop_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``shift``, ``kg_per_hour``, ``hourly_rate``, ``customers_served_daily``, ``rating``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butcher |
        """
        shop = shop or self.generate_butcher_shop()
        name = name or self._person()
        record = {
            "butcher_id": f"butb_{secrets.token_hex(4)}",
            "butcher_code": f"BTR-{random.randint(10000, 99999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@butcher.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Beef Cuts", "Lamb Cuts", "Camel Meat", "Poultry", "Sausages", "Grill Cuts", "Aging & Butchery", "Custom Cutting", "Marination"]),
            "certifications": random.sample(["Food Safety Level 1", "Food Safety Level 2", "HACCP", "Meat Cutting Diploma", "Cold Chain", "First Aid", "Halal Handling"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 28),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi", "Tagalog"], k=random.randint(1, 3)),
            "shift": random.choice(["Morning", "Evening", "Night", "Rotating"]),
            "kg_per_hour": round(random.uniform(8, 45), 1),
            "hourly_rate": round(random.uniform(50, 180), 2),
            "customers_served_daily": random.randint(10, 180),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "shop": shop,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_shift", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Custom cutting specialist", "Beef expert", "Bilingual", "Fast service"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butcher Customer")
    def generate_butcher_customer(self, shop=None, name=None, customer_type=None, status=None, overrides=None):
        """Generates a customer with type, contact, address, preferences and order history.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``shop_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_meat``, ``favorite_cut``, ``preferred_preparation``, ``preferred_weight_kg``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``subscription_active``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butcher Customer |
        """
        shop = shop or self.generate_butcher_shop()
        name = name or self._person()
        record = {
            "customer_id": f"butcu_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "customer_type": customer_type or random.choice(["Individual", "Individual", "Family", "Restaurant", "Hotel", "Caterer", "Grill House"]),
            "city": shop.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'North Street'])}",
            "favorite_meat": random.choice(self.MEAT_TYPES),
            "favorite_cut": random.choice(self.CUT_TYPES),
            "preferred_preparation": random.choice(self.PREPARATIONS),
            "preferred_weight_kg": round(random.uniform(0.5, 8.0), 2),
            "delivery_preferred": random.choice([True, True, False]),
            "orders_count": random.randint(1, 250),
            "lifetime_spend": round(random.uniform(60, 18000), 2),
            "loyalty_points": random.randint(0, 1600),
            "subscription_active": random.choice([True, False]),
            "shop": shop,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "new", "vip", "inactive"]),
            "notes": random.choice(["", "Prefers lean meat", "No fat", "Cubes for grilling", "Corporate account"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meat Product")
    def generate_meat_product(self, shop=None, name=None, meat_type=None, cut_type=None, weight_kg=None, price_per_kg=None, overrides=None):
        """Generates a meat product with type, cut, weight, price per kg, total price, cost, margin and shelf life.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``meat_type`` (default ``None``): Optional meat type override; a realistic value is chosen when omitted.
        - ``cut_type`` (default ``None``): Optional cut type override; a realistic value is chosen when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``price_per_kg`` (default ``None``): Optional price per kg value; the default or a generated value is used when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``shop_id``, ``shop_name``, ``name``, ``meat_type``, ``cut_type``, ``preparation``, ``weight_kg``, ``price_per_kg``, ``total_price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``origin``, ``grade``, ``fat_percent``, ``bone_in``, ``halal_certified``, ``packaging``, ``storage``, ``prepared_date``, ``expiry_date``, ``available``, ``stock_kg``, ``units_sold_weekly``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meat Product |
        """
        shop = shop or self.generate_butcher_shop()
        meat_type = meat_type or random.choice(shop.get("meat_types", self.MEAT_TYPES))
        cut_type = cut_type or random.choice(shop.get("cut_types", self.CUT_TYPES))
        name = name or f"{meat_type} {cut_type}"
        weight = float(weight_kg) if weight_kg is not None else round(random.uniform(0.5, 12.0), 2)
        price = float(price_per_kg) if price_per_kg is not None else round(random.uniform(28, 145), 2)
        total = round(weight * price, 2)
        cost = round(total * random.uniform(0.58, 0.78), 2)
        record = {
            "product_id": f"butp_{secrets.token_hex(4)}",
            "sku": f"MEAT-{random.randint(10000, 99999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "name": name,
            "meat_type": meat_type,
            "cut_type": cut_type,
            "preparation": random.choice(shop.get("preparations", self.PREPARATIONS)),
            "weight_kg": weight,
            "price_per_kg": price,
            "total_price": total,
            "cost_price": cost,
            "margin_amount": round(total - cost, 2),
            "margin_percent": round((total - cost) / total * 100.0, 1) if total else 0.0,
            "origin": random.choice(shop.get("origins", ["Saudi", "Australia", "New Zealand", "Brazil"])),
            "grade": random.choice(["Premium", "Premium", "Choice", "Standard"]),
            "fat_percent": round(random.uniform(2.0, 25.0), 1),
            "bone_in": random.choice([True, False]),
            "halal_certified": True,
            "packaging": random.choice(["Vacuum Pack", "Tray Wrap", "Paper Wrap", "Butcher Paper"]),
            "storage": random.choice(["Chilled 0-4C", "Frozen -18C"]),
            "prepared_date": self._date_from_days(0).isoformat(),
            "expiry_date": self._date_from_days(random.choice([2, 3, 5, 7, 14, 30])).isoformat(),
            "available": random.choice([True, True, True, False]),
            "stock_kg": round(random.uniform(0, 80), 2),
            "units_sold_weekly": random.randint(0, 200),
            "shop": shop,
            "currency": shop.get("currency", "SAR"),
            "status": random.choice(["fresh", "fresh", "fresh", "chilled", "frozen", "low_stock", "sold_out"]),
            "notes": random.choice(["", "Best seller", "Grill ready", "Lean cut", "Trimmed daily"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meat Order")
    def generate_meat_order(self, shop=None, product=None, customer=None, quantity_kg=None, order_date=None, status=None, overrides=None):
        """Generates a meat order with weight, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``quantity_kg`` (default ``None``): Optional quantity kg value; the default or a generated value is used when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``meat_type``, ``cut_type``, ``preparation``, ``quantity_kg``, ``price_per_kg``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``fulfillment``, ``cut_to_order``, ``vacuum_packed``, ``payment_method``, ``paid``, ``shop``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meat Order |
        """
        shop = shop or self.generate_butcher_shop()
        product = product or self.generate_meat_product(shop=shop)
        customer = customer or self.generate_butcher_customer(shop=shop)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        qty = float(quantity_kg) if quantity_kg is not None else round(random.uniform(0.5, 10.0), 2)
        price = float(product.get("price_per_kg", 55.0))
        subtotal = round(qty * price, 2)
        discount_pct = 10 if qty >= 5 else (5 if qty >= 3 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        delivery = round(random.choice([0, 10, 15, 20, 25]), 2)
        vat = round((subtotal - discount + delivery) * 0.15, 2)
        record = {
            "order_id": f"buto_{secrets.token_hex(4)}",
            "order_number": f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "product_id": product.get("product_id"),
            "product_name": product.get("name"),
            "meat_type": product.get("meat_type"),
            "cut_type": product.get("cut_type"),
            "preparation": product.get("preparation"),
            "quantity_kg": qty,
            "price_per_kg": price,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "delivery_fee": delivery,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + delivery + vat, 2),
            "order_date": day.isoformat(),
            "pickup_date": (day + timedelta(days=random.choice([0, 1, 1, 2]))).isoformat(),
            "fulfillment": random.choice(["Pickup", "Pickup", "Delivery"]),
            "cut_to_order": random.choice([True, True, False]),
            "vacuum_packed": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Bank Transfer"]),
            "paid": random.choice([True, True, False]),
            "shop": shop,
            "product": product,
            "customer": customer,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["placed", "placed", "confirmed", "cutting", "packed", "ready", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Cut into cubes", "Trim fat", "Vacuum pack separately", "Call on arrival"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meat Delivery")
    def generate_meat_delivery(self, shop=None, order=None, driver=None, delivery_date=None, status=None, overrides=None):
        """Generates a meat delivery with driver, distance, cold-chain check, fee, tip and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``shop_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``dispatch_time``, ``distance_km``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``temperature_c``, ``cold_chain_ok``, ``contactless``, ``shop``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meat Delivery |
        """
        shop = shop or self.generate_butcher_shop()
        order = order or self.generate_meat_order(shop=shop)
        driver = driver or self._person()
        day = date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0)
        distance = round(random.uniform(1.0, 25.0), 1)
        fee = float(order.get("delivery_fee", 15.0))
        tip = round(random.choice([0, 5, 10, 15]), 2)
        estimated = random.randint(20, 60)
        actual = max(10, estimated + random.randint(-5, 20))
        record = {
            "delivery_id": f"butd_{secrets.token_hex(4)}",
            "delivery_code": f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "shop_id": shop.get("shop_id"),
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "customer_id": order.get("customer_id"),
            "customer_name": order.get("customer_name"),
            "driver_name": driver,
            "date": day.isoformat(),
            "dispatch_time": random.choice(["09:05", "11:10", "14:15", "17:20", "19:25"]),
            "distance_km": distance,
            "vehicle": random.choice(["Refrigerated Van", "Insulated Box", "Motorbike", "Pickup"]),
            "estimated_minutes": estimated,
            "actual_minutes": actual,
            "delivery_fee": fee,
            "tip": tip,
            "total_collected": round(fee + tip, 2),
            "on_time": actual <= estimated,
            "temperature_c": round(random.uniform(0.0, 5.5), 1),
            "cold_chain_ok": random.choice([True, True, True, False]),
            "contactless": random.choice([True, True, False]),
            "shop": shop,
            "order": order,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["assigned", "out_for_delivery", "delivered", "delivered", "delivered", "delayed", "failed", "cancelled"]),
            "notes": random.choice(["", "Keep cold", "Left with security", "Customer called", "Delivered on time"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butcher Shop Supplier")
    def generate_butcher_shop_supplier(self, shop=None, name=None, category=None, status=None, overrides=None):
        """Generates a supplier with category, products, lead time, cold chain, terms and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``supplier_id``, ``supplier_code``, ``shop_id``, ``name``, ``contact_person``, ``email``, ``phone``, ``category``, ``products_supplied``, ``city``, ``lead_time_days``, ``minimum_order_kg``, ``payment_terms``, ``delivery_fee``, ``cold_chain_certified``, ``halal_certified``, ``quality_rating``, ``on_time_delivery_percent``, ``contract_expiry``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butcher Shop Supplier |
        """
        shop = shop or self.generate_butcher_shop()
        name = name or random.choice(["Saudi Livestock Co", "Gulf Meat Import", "Fresh Farm Poultry", "Al Noor Abattoir", "Premium Beef Supply", "Local Farm Collective", "Cold Chain Logistics"])
        record = {
            "supplier_id": f"buts_{secrets.token_hex(4)}",
            "supplier_code": f"SUPP-{random.randint(1000, 9999)}",
            "shop_id": shop.get("shop_id"),
            "name": name,
            "contact_person": self._person(),
            "email": f"orders_{secrets.token_hex(3)}@supplier.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "category": category or random.choice(["Beef", "Lamb", "Poultry", "Camel", "Imported Meat", "Local Farm", "Abattoir", "Packaging"]),
            "products_supplied": random.sample(["Beef", "Lamb", "Chicken", "Camel", "Turkey", "Duck", "Vacuum bags", "Trays", "Labels"], k=random.randint(2, 5)),
            "city": random.choice(self.CITIES),
            "lead_time_days": random.randint(1, 10),
            "minimum_order_kg": random.randint(10, 500),
            "payment_terms": random.choice(["Cash", "Net 7", "Net 15", "Net 30", "Net 45"]),
            "delivery_fee": round(random.uniform(0, 300), 2),
            "cold_chain_certified": random.choice([True, True, False]),
            "halal_certified": True,
            "quality_rating": round(random.uniform(3.8, 5.0), 1),
            "on_time_delivery_percent": round(random.uniform(78, 100), 1),
            "contract_expiry": self._date_from_days(random.randint(30, 540)).isoformat(),
            "shop": shop,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "preferred", "on_hold", "inactive"]),
            "notes": random.choice(["", "Reliable supplier", "Cold chain certified", "Local farm", "Requires weekend notice"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meat Box Subscription")
    def generate_meat_box_subscription(self, shop=None, customer=None, plan=None, weeks=None, start_date=None, status=None, overrides=None):
        """Generates a meat box subscription with plan, weekly boxes, discount, VAT, total and remaining boxes.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``shop_id``, ``shop_name``, ``customer_id``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``weeks``, ``boxes_included``, ``boxes_delivered``, ``boxes_remaining``, ``price_per_box``, ``weight_per_box_kg``, ``items_per_box``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``delivery_day``, ``delivery_window``, ``pause_allowed``, ``auto_renew``, ``shop``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meat Box Subscription |
        """
        shop = shop or self.generate_butcher_shop()
        customer = customer or self.generate_butcher_customer(shop=shop)
        plan = plan if plan in self.PLANS else random.choice(list(self.PLANS.keys()))
        duration = int(weeks) if weeks is not None else random.choice([2, 4, 8, 12, 16])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        price = float(self.PLANS[plan])
        subtotal = round(price * duration, 2)
        discount_pct = 15 if duration >= 12 else (10 if duration >= 8 else (5 if duration >= 4 else 0))
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "subscription_id": f"butsub_{secrets.token_hex(4)}",
            "subscription_number": f"SUB-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "plan": plan,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 7)).isoformat(),
            "weeks": duration,
            "boxes_included": duration,
            "boxes_delivered": random.randint(0, duration),
            "boxes_remaining": 0,
            "price_per_box": price,
            "weight_per_box_kg": random.choice([2.5, 4.0, 5.0, 7.5, 10.0]),
            "items_per_box": random.randint(3, 8),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "delivery_day": random.choice(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]),
            "delivery_window": random.choice(["09:00-12:00", "14:00-17:00", "17:00-20:00"]),
            "pause_allowed": random.choice([True, True, False]),
            "auto_renew": random.choice([True, False]),
            "shop": shop,
            "customer": customer,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "paused", "pending", "expired", "cancelled"]),
            "notes": random.choice(["", "No lamb", "Extra mince", "Vacuum pack all", "Auto-renew enabled"]),
        }
        record["boxes_remaining"] = max(0, duration - int(record["boxes_delivered"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meat Quality Inspection")
    def generate_meat_quality_inspection(self, shop=None, product=None, inspector=None, inspection_date=None, status=None, overrides=None):
        """Generates a quality inspection with temperature, score, grade, findings and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``shop_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``inspection_type``, ``temperature_c``, ``temperature_ok``, ``checks_performed``, ``issues_found``, ``issue_types``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``photos_count``, ``shop``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meat Quality Inspection |
        """
        shop = shop or self.generate_butcher_shop()
        product = product or self.generate_meat_product(shop=shop)
        inspector = inspector or self._person()
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        temp = round(random.uniform(-2.0, 7.5), 1)
        checks = 6
        issues = random.randint(0, 3)
        score = max(0, 100 - issues * random.randint(8, 15))
        grade = "A" if score >= 90 else ("B" if score >= 80 else ("C" if score >= 65 else "D"))
        record = {
            "inspection_id": f"butqi_{secrets.token_hex(4)}",
            "inspection_code": f"QI-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "shop_id": shop.get("shop_id"),
            "product_id": product.get("product_id"),
            "product_name": product.get("name"),
            "inspector_name": inspector,
            "date": day.isoformat(),
            "inspection_type": random.choice(["Incoming", "Daily Check", "Pre-sale", "Cold Room", "Supplier Audit", "Complaint Follow-up"]),
            "temperature_c": temp,
            "temperature_ok": -1.0 <= temp <= 4.5,
            "checks_performed": checks,
            "issues_found": issues,
            "issue_types": random.sample(["Temperature deviation", "Packaging damage", "Label missing", "Color variation", "Odor", "Expiry near"], k=min(issues, 6)),
            "score": score,
            "grade": grade,
            "passed": score >= 80 and -1.0 <= temp <= 4.5,
            "corrective_action": "None" if (score >= 80 and -1.0 <= temp <= 4.5) else random.choice(["Move to cold room", "Discard batch", "Relabel", "Recheck temperature", "Notify supplier"]),
            "batch_number": f"B-{random.randint(10000, 99999)}",
            "photos_count": random.randint(0, 8),
            "shop": shop,
            "product": product,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed"]),
            "notes": random.choice(["", "Cold chain intact", "Supplier notified", "Recheck in 2 hours", "Batch approved"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butcher Shop Invoice")
    def generate_butcher_shop_invoice(self, shop=None, order=None, subscription=None, delivery=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled butcher invoice from orders, subscriptions and deliveries.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``delivery`` (default ``None``): Optional delivery value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``shop_id``, ``shop_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``shop``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butcher Shop Invoice |
        """
        shop = shop or self.generate_butcher_shop()
        items = []
        if order:
            items.append({"description": f"{order.get('quantity_kg', 0)} kg {order.get('product_name', 'Meat')}", "quantity": 1, "unit_price": float(order.get("subtotal", 0.0))})
            if float(order.get("delivery_fee", 0.0) or 0.0) > 0:
                items.append({"description": "Order delivery", "quantity": 1, "unit_price": float(order.get("delivery_fee", 0.0))})
        if subscription:
            items.append({"description": f"{subscription.get('plan', '')} ({subscription.get('weeks', 1)} weeks)", "quantity": 1, "unit_price": float(subscription.get("subtotal", 0.0))})
        if delivery and not order:
            items.append({"description": f"Delivery ({delivery.get('distance_km', 0)} km)", "quantity": 1, "unit_price": float(delivery.get("delivery_fee", 0.0))})
        if not items:
            items.append({"description": "Butcher shop order", "quantity": 1, "unit_price": 100.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"buti_{secrets.token_hex(4)}",
            "invoice_number": f"INV-BUT-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": shop.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Bank Transfer"]),
            "shop": shop,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Subscription included", "Order included", "Delivery included"]),
        }
        return self._merge_overrides(record, overrides)
