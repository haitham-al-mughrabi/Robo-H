import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SeafoodMarketDataGenerator:
    """
    Robot Framework library for seafood-market test data: markets, fishmongers,
    customers, seafood products, orders, deliveries, suppliers, freshness
    inspections, seafood box subscriptions and invoices.

    Generators are dynamic, derive product prices, margins, order weights,
    delivery timing, inspection grades, subscription totals and invoice totals
    from linked records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${market}= | Generate Seafood Market | city=Riyadh |
    | ${product}= | Generate Seafood Product | fish_type=Salmon | weight_kg=2 |
    | ${order}= | Generate Seafood Order | quantity_kg=3 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FISH_TYPES = ["Hammour", "Salmon", "Tuna", "Sea Bass", "Sea Bream", "Shrimp", "Crab", "Lobster", "Calamari", "Oysters", "Mussels", "Sardines", "Snapper", "Kingfish"]
    CUT_TYPES = ["Whole", "Fillet", "Steak", "Cleaned", "Deveined", "Shell-On", "Peeled", "Live", "Smoked", "Marinated"]
    PLANS = {"Weekly Catch Box": 280.0, "Family Seafood Box": 520.0, "Premium Grill Box": 760.0, "Shrimp Lovers Box": 340.0, "Healthy Fish Box": 420.0, "Chef Selection Box": 950.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    MARKET_NAMES = ["Blue Sea Market", "Fresh Catch", "Al Noor Seafood", "Ocean Basket", "Gulf Fish Market", "Red Sea Seafood", "Daily Catch", "Pearl Fish Market"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SeafoodMarketDataGenerator.FIRST_NAMES)} {random.choice(SeafoodMarketDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Seafood Market Fish Types")
    def get_seafood_market_fish_types(self):
        """Returns supported seafood market fish and shellfish types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Seafood Market Fish Types |
        """
        return list(self.FISH_TYPES)

    @keyword("Get Seafood Market Cut Types")
    def get_seafood_market_cut_types(self):
        """Returns supported seafood market cut and preparation types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Seafood Market Cut Types |
        """
        return list(self.CUT_TYPES)

    @keyword("Generate Seafood Market")
    def generate_seafood_market(self, name=None, city=None, status=None, overrides=None):
        """Generates a seafood market with counters, cold rooms, fishmongers, services, prices and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``market_id``, ``market_code``, ``name``, ``owner_name``, ``head_fishmonger``, ``market_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``cold_rooms_count``, ``ice_machines``, ``fishmongers_count``, ``staff_count``, ``fish_types``, ``cut_types``, ``origins``, ``fresh_daily``, ``custom_cleaning``, ``fillet_service``, ``marination_service``, ``vacuum_packing``, ``delivery_service``, ``seafood_boxes``, ``grill_ready``, ``live_tanks``, ``haccp``, ``cold_chain_monitored``, ``halal_certified``, ``delivery_radius_km``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Seafood Market |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.MARKET_NAMES)} {city}"
        record = {
            "market_id": f"sea_{secrets.token_hex(4)}",
            "market_code": f"SEA-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "head_fishmonger": self._person(),
            "market_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Corniche Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"orders_{secrets.token_hex(3)}@seafood.example.sa",
            "website": f"https://www.seafood_{secrets.token_hex(2)}.example.sa",
            "branches_count": random.randint(1, 20),
            "cold_rooms_count": random.randint(1, 10),
            "ice_machines": random.randint(1, 6),
            "fishmongers_count": random.randint(2, 30),
            "staff_count": random.randint(5, 90),
            "fish_types": random.sample(self.FISH_TYPES, k=random.randint(6, 12)),
            "cut_types": random.sample(self.CUT_TYPES, k=random.randint(5, 9)),
            "origins": random.sample(["Saudi", "Red Sea", "Oman", "Norway", "Chile", "Vietnam", "India", "Local Farm"], k=random.randint(2, 4)),
            "fresh_daily": True,
            "custom_cleaning": random.choice([True, True, True]),
            "fillet_service": random.choice([True, True, False]),
            "marination_service": random.choice([True, True, False]),
            "vacuum_packing": random.choice([True, True, False]),
            "delivery_service": random.choice([True, True, False]),
            "seafood_boxes": random.choice([True, True, False]),
            "grill_ready": random.choice([True, False]),
            "live_tanks": random.choice([True, True, False]),
            "haccp": random.choice([True, True, False]),
            "cold_chain_monitored": True,
            "halal_certified": True,
            "delivery_radius_km": random.randint(3, 80),
            "opening_hours": random.choice(["07:00-23:00", "08:00-22:00", "06:00-00:00", "24 hours"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1400),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "cleaning", "maintenance", "closed"]),
            "notes": random.choice(["", "Fresh daily catch", "Custom filleting", "Live tanks", "Seafood boxes"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fishmonger")
    def generate_fishmonger(self, market=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a fishmonger with specialty, certifications, experience, languages and status.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``fishmonger_id``, ``fishmonger_code``, ``market_id``, ``market_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``shift``, ``cleaning_speed_kg_per_hour``, ``hourly_rate``, ``customers_served_daily``, ``rating``, ``market``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fishmonger |
        """
        market = market or self.generate_seafood_market()
        name = name or self._person()
        record = {
            "fishmonger_id": f"seaf_{secrets.token_hex(4)}",
            "fishmonger_code": f"FSH-{random.randint(10000, 99999)}",
            "market_id": market.get("market_id"),
            "market_name": market.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@fishmonger.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Filleting", "Shellfish", "Live Fish", "Salmon", "Local Fish", "Grill Preparation", "Custom Cleaning", "Marination", "Quality Inspection"]),
            "certifications": random.sample(["Food Safety Level 1", "Food Safety Level 2", "HACCP", "Seafood Handling", "Cold Chain", "First Aid"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 28),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi", "Tagalog", "Filipino"], k=random.randint(1, 3)),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Rotating"]),
            "cleaning_speed_kg_per_hour": round(random.uniform(10, 55), 1),
            "hourly_rate": round(random.uniform(50, 190), 2),
            "customers_served_daily": random.randint(10, 200),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "market": market,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_shift", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Filleting specialist", "Shellfish expert", "Bilingual", "Fast service"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Seafood Customer")
    def generate_seafood_customer(self, market=None, name=None, customer_type=None, status=None, overrides=None):
        """Generates a customer with type, contact, address, preferences and order history.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``market_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_fish``, ``favorite_cut``, ``preferred_weight_kg``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``subscription_active``, ``market``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Seafood Customer |
        """
        market = market or self.generate_seafood_market()
        name = name or self._person()
        record = {
            "customer_id": f"seacu_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "market_id": market.get("market_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "customer_type": customer_type or random.choice(["Individual", "Individual", "Family", "Restaurant", "Hotel", "Caterer", "Grill House"]),
            "city": market.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}",
            "favorite_fish": random.choice(self.FISH_TYPES),
            "favorite_cut": random.choice(self.CUT_TYPES),
            "preferred_weight_kg": round(random.uniform(0.5, 8.0), 2),
            "delivery_preferred": random.choice([True, True, False]),
            "orders_count": random.randint(1, 220),
            "lifetime_spend": round(random.uniform(60, 20000), 2),
            "loyalty_points": random.randint(0, 1500),
            "subscription_active": random.choice([True, False]),
            "market": market,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "new", "vip", "inactive"]),
            "notes": random.choice(["", "Prefers fillets", "No shell", "Grill preparation", "Corporate account"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Seafood Product")
    def generate_seafood_product(self, market=None, name=None, fish_type=None, cut_type=None, weight_kg=None, price_per_kg=None, overrides=None):
        """Generates a seafood product with type, cut, weight, price, total price, cost, margin and storage.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``fish_type`` (default ``None``): Optional fish type override; a realistic value is chosen when omitted.
        - ``cut_type`` (default ``None``): Optional cut type override; a realistic value is chosen when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``price_per_kg`` (default ``None``): Optional price per kg value; the default or a generated value is used when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``market_id``, ``market_name``, ``name``, ``fish_type``, ``cut_type``, ``preparation``, ``weight_kg``, ``price_per_kg``, ``total_price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``origin``, ``wild_or_farmed``, ``freshness``, ``halal_certified``, ``packaging``, ``storage``, ``prepared_date``, ``expiry_date``, ``calories_per_100g``, ``protein_g_per_100g``, ``available``, ``stock_kg``, ``units_sold_weekly``, ``market``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Seafood Product |
        """
        market = market or self.generate_seafood_market()
        fish_type = fish_type or random.choice(market.get("fish_types", self.FISH_TYPES))
        cut_type = cut_type or random.choice(market.get("cut_types", self.CUT_TYPES))
        name = name or f"{fish_type} {cut_type}"
        weight = float(weight_kg) if weight_kg is not None else round(random.uniform(0.5, 12.0), 2)
        base_range = (35, 90) if fish_type in ("Hammour", "Salmon", "Tuna", "Sea Bass", "Sea Bream", "Snapper", "Kingfish") else (25, 160)
        price = float(price_per_kg) if price_per_kg is not None else round(random.uniform(*base_range), 2)
        total = round(weight * price, 2)
        cost = round(total * random.uniform(0.55, 0.78), 2)
        record = {
            "product_id": f"seap_{secrets.token_hex(4)}",
            "sku": f"SEA-{random.randint(10000, 99999)}",
            "market_id": market.get("market_id"),
            "market_name": market.get("name"),
            "name": name,
            "fish_type": fish_type,
            "cut_type": cut_type,
            "preparation": random.choice(["Fresh", "Cleaned", "Filleted", "Deveined", "Marinated", "Smoked"]),
            "weight_kg": weight,
            "price_per_kg": price,
            "total_price": total,
            "cost_price": cost,
            "margin_amount": round(total - cost, 2),
            "margin_percent": round((total - cost) / total * 100.0, 1) if total else 0.0,
            "origin": random.choice(market.get("origins", ["Saudi", "Red Sea", "Oman", "Norway", "Chile"])),
            "wild_or_farmed": random.choice(["Wild", "Farmed", "Wild", "Farmed"]),
            "freshness": random.choice(["Fresh", "Fresh", "Fresh", "Chilled", "Frozen"]),
            "halal_certified": True,
            "packaging": random.choice(["Vacuum Pack", "Ice Box", "Tray Wrap", "Paper Wrap", "Live Bag"]),
            "storage": random.choice(["Ice 0-2C", "Chilled 0-4C", "Frozen -18C", "Live Tank"]),
            "prepared_date": self._date_from_days(0).isoformat(),
            "expiry_date": self._date_from_days(random.choice([1, 2, 3, 5, 7, 14, 30])).isoformat(),
            "calories_per_100g": random.randint(70, 250),
            "protein_g_per_100g": round(random.uniform(12, 26), 1),
            "available": random.choice([True, True, True, False]),
            "stock_kg": round(random.uniform(0, 80), 2),
            "units_sold_weekly": random.randint(0, 200),
            "market": market,
            "currency": market.get("currency", "SAR"),
            "status": random.choice(["fresh", "fresh", "fresh", "chilled", "frozen", "low_stock", "sold_out"]),
            "notes": random.choice(["", "Best seller", "Fresh catch", "Grill ready", "Wild caught"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Seafood Order")
    def generate_seafood_order(self, market=None, product=None, customer=None, quantity_kg=None, order_date=None, status=None, overrides=None):
        """Generates a seafood order with weight, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``quantity_kg`` (default ``None``): Optional quantity kg value; the default or a generated value is used when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``market_id``, ``market_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``fish_type``, ``cut_type``, ``preparation``, ``quantity_kg``, ``price_per_kg``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``fulfillment``, ``cleaned_to_order``, ``vacuum_packed``, ``ice_pack_included``, ``payment_method``, ``paid``, ``market``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Seafood Order |
        """
        market = market or self.generate_seafood_market()
        product = product or self.generate_seafood_product(market=market)
        customer = customer or self.generate_seafood_customer(market=market)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        qty = float(quantity_kg) if quantity_kg is not None else round(random.uniform(0.5, 10.0), 2)
        price = float(product.get("price_per_kg", 65.0))
        subtotal = round(qty * price, 2)
        discount_pct = 10 if qty >= 5 else (5 if qty >= 3 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        delivery = round(random.choice([0, 10, 15, 20, 25]), 2)
        vat = round((subtotal - discount + delivery) * 0.15, 2)
        record = {
            "order_id": f"seao_{secrets.token_hex(4)}",
            "order_number": f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "market_id": market.get("market_id"),
            "market_name": market.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "product_id": product.get("product_id"),
            "product_name": product.get("name"),
            "fish_type": product.get("fish_type"),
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
            "cleaned_to_order": random.choice([True, True, False]),
            "vacuum_packed": random.choice([True, True, False]),
            "ice_pack_included": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Bank Transfer"]),
            "paid": random.choice([True, True, False]),
            "market": market,
            "product": product,
            "customer": customer,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["placed", "placed", "confirmed", "cleaning", "packed", "ready", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Clean and fillet", "Keep on ice", "Vacuum pack separately", "Call on arrival"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Seafood Delivery")
    def generate_seafood_delivery(self, market=None, order=None, driver=None, delivery_date=None, status=None, overrides=None):
        """Generates a seafood delivery with driver, distance, cold-chain check, fee, tip and status.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``market_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``dispatch_time``, ``distance_km``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``temperature_c``, ``cold_chain_ok``, ``contactless``, ``market``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Seafood Delivery |
        """
        market = market or self.generate_seafood_market()
        order = order or self.generate_seafood_order(market=market)
        driver = driver or self._person()
        day = date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0)
        distance = round(random.uniform(1.0, 30.0), 1)
        fee = float(order.get("delivery_fee", 15.0))
        tip = round(random.choice([0, 5, 10, 15]), 2)
        estimated = random.randint(20, 60)
        actual = max(10, estimated + random.randint(-5, 20))
        record = {
            "delivery_id": f"sead_{secrets.token_hex(4)}",
            "delivery_code": f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "market_id": market.get("market_id"),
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
            "temperature_c": round(random.uniform(-1.0, 4.5), 1),
            "cold_chain_ok": random.choice([True, True, True, False]),
            "contactless": random.choice([True, True, False]),
            "market": market,
            "order": order,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["assigned", "out_for_delivery", "delivered", "delivered", "delivered", "delayed", "failed", "cancelled"]),
            "notes": random.choice(["", "Keep on ice", "Left with security", "Customer called", "Delivered on time"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Seafood Supplier")
    def generate_seafood_supplier(self, market=None, name=None, category=None, status=None, overrides=None):
        """Generates a supplier with category, products, lead time, cold chain, terms and status.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``supplier_id``, ``supplier_code``, ``market_id``, ``name``, ``contact_person``, ``email``, ``phone``, ``category``, ``products_supplied``, ``city``, ``lead_time_days``, ``minimum_order_kg``, ``payment_terms``, ``delivery_fee``, ``cold_chain_certified``, ``halal_certified``, ``quality_rating``, ``on_time_delivery_percent``, ``contract_expiry``, ``market``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Seafood Supplier |
        """
        market = market or self.generate_seafood_market()
        name = name or random.choice(["Red Sea Fisheries", "Gulf Aquaculture", "Ocean Import Co", "Fresh Catch Supply", "Nordic Salmon", "Local Fishermen Coop", "Cold Chain Logistics"])
        record = {
            "supplier_id": f"seas_{secrets.token_hex(4)}",
            "supplier_code": f"SUPP-{random.randint(1000, 9999)}",
            "market_id": market.get("market_id"),
            "name": name,
            "contact_person": self._person(),
            "email": f"orders_{secrets.token_hex(3)}@supplier.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "category": category or random.choice(["Local Fish", "Imported Fish", "Shellfish", "Farmed Fish", "Frozen Seafood", "Smoked Fish", "Ice & Packaging"]),
            "products_supplied": random.sample(["Hammour", "Salmon", "Tuna", "Shrimp", "Crab", "Lobster", "Calamari", "Oysters", "Ice", "Boxes"], k=random.randint(2, 5)),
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
            "market": market,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "preferred", "on_hold", "inactive"]),
            "notes": random.choice(["", "Reliable supplier", "Cold chain certified", "Local fisheries", "Requires 2-day notice"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Seafood Freshness Inspection")
    def generate_seafood_freshness_inspection(self, market=None, product=None, inspector=None, inspection_date=None, status=None, overrides=None):
        """Generates a freshness inspection with temperature, sensory checks, score, grade, passed and action.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``market_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``inspection_type``, ``temperature_c``, ``temperature_ok``, ``eyes_clear``, ``gills_red``, ``smell_fresh``, ``flesh_firm``, ``issues_found``, ``issue_types``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``photos_count``, ``market``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Seafood Freshness Inspection |
        """
        market = market or self.generate_seafood_market()
        product = product or self.generate_seafood_product(market=market)
        inspector = inspector or self._person()
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        temp = round(random.uniform(-1.5, 6.5), 1)
        issues = random.randint(0, 3)
        score = max(0, 100 - issues * random.randint(8, 16))
        grade = "A" if score >= 90 else ("B" if score >= 80 else ("C" if score >= 65 else "D"))
        passed = score >= 80 and -1.0 <= temp <= 4.5
        record = {
            "inspection_id": f"seaqi_{secrets.token_hex(4)}",
            "inspection_code": f"QI-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "market_id": market.get("market_id"),
            "product_id": product.get("product_id"),
            "product_name": product.get("name"),
            "inspector_name": inspector,
            "date": day.isoformat(),
            "inspection_type": random.choice(["Incoming", "Daily Check", "Pre-sale", "Cold Room", "Supplier Audit", "Complaint Follow-up"]),
            "temperature_c": temp,
            "temperature_ok": -1.0 <= temp <= 4.5,
            "eyes_clear": random.choice([True, True, True, False]),
            "gills_red": random.choice([True, True, True, False]),
            "smell_fresh": random.choice([True, True, True, False]),
            "flesh_firm": random.choice([True, True, True, False]),
            "issues_found": issues,
            "issue_types": random.sample(["Temperature deviation", "Dull eyes", "Bad smell", "Soft flesh", "Packaging damage", "Expiry near"], k=min(issues, 6)),
            "score": score,
            "grade": grade,
            "passed": passed,
            "corrective_action": "None" if passed else random.choice(["Move to colder storage", "Discard batch", "Relabel", "Recheck temperature", "Notify supplier"]),
            "batch_number": f"B-{random.randint(10000, 99999)}",
            "photos_count": random.randint(0, 8),
            "market": market,
            "product": product,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed"]),
            "notes": random.choice(["", "Cold chain intact", "Supplier notified", "Recheck in 2 hours", "Batch approved"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Seafood Box Subscription")
    def generate_seafood_box_subscription(self, market=None, customer=None, plan=None, weeks=None, start_date=None, status=None, overrides=None):
        """Generates a seafood box subscription with plan, weekly boxes, discount, VAT, total and remaining boxes.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``market_id``, ``market_name``, ``customer_id``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``weeks``, ``boxes_included``, ``boxes_delivered``, ``boxes_remaining``, ``price_per_box``, ``weight_per_box_kg``, ``items_per_box``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``delivery_day``, ``delivery_window``, ``ice_pack_included``, ``pause_allowed``, ``auto_renew``, ``market``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Seafood Box Subscription |
        """
        market = market or self.generate_seafood_market()
        customer = customer or self.generate_seafood_customer(market=market)
        plan = plan if plan in self.PLANS else random.choice(list(self.PLANS.keys()))
        duration = int(weeks) if weeks is not None else random.choice([2, 4, 8, 12, 16])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        price = float(self.PLANS[plan])
        subtotal = round(price * duration, 2)
        discount_pct = 15 if duration >= 12 else (10 if duration >= 8 else (5 if duration >= 4 else 0))
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "subscription_id": f"seasub_{secrets.token_hex(4)}",
            "subscription_number": f"SUB-{random.randint(100000, 999999)}",
            "market_id": market.get("market_id"),
            "market_name": market.get("name"),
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
            "weight_per_box_kg": random.choice([2.0, 3.5, 5.0, 7.0, 10.0]),
            "items_per_box": random.randint(3, 7),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "delivery_day": random.choice(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]),
            "delivery_window": random.choice(["09:00-12:00", "14:00-17:00", "17:00-20:00"]),
            "ice_pack_included": True,
            "pause_allowed": random.choice([True, True, False]),
            "auto_renew": random.choice([True, False]),
            "market": market,
            "customer": customer,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "paused", "pending", "expired", "cancelled"]),
            "notes": random.choice(["", "No shellfish", "Extra shrimp", "Clean all fish", "Auto-renew enabled"]),
        }
        record["boxes_remaining"] = max(0, duration - int(record["boxes_delivered"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Seafood Market Invoice")
    def generate_seafood_market_invoice(self, market=None, order=None, subscription=None, delivery=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled seafood invoice from orders, subscriptions and deliveries.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``delivery`` (default ``None``): Optional delivery value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``market_id``, ``market_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``market``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Seafood Market Invoice |
        """
        market = market or self.generate_seafood_market()
        items = []
        if order:
            items.append({"description": f"{order.get('quantity_kg', 0)} kg {order.get('product_name', 'Seafood')}", "quantity": 1, "unit_price": float(order.get("subtotal", 0.0))})
            if float(order.get("delivery_fee", 0.0) or 0.0) > 0:
                items.append({"description": "Order delivery", "quantity": 1, "unit_price": float(order.get("delivery_fee", 0.0))})
        if subscription:
            items.append({"description": f"{subscription.get('plan', '')} ({subscription.get('weeks', 1)} weeks)", "quantity": 1, "unit_price": float(subscription.get("subtotal", 0.0))})
        if delivery and not order:
            items.append({"description": f"Delivery ({delivery.get('distance_km', 0)} km)", "quantity": 1, "unit_price": float(delivery.get("delivery_fee", 0.0))})
        if not items:
            items.append({"description": "Seafood market order", "quantity": 1, "unit_price": 100.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"seai_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SEA-{random.randint(100000, 999999)}",
            "market_id": market.get("market_id"),
            "market_name": market.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": market.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Bank Transfer"]),
            "market": market,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Subscription included", "Order included", "Delivery included"]),
        }
        return self._merge_overrides(record, overrides)
