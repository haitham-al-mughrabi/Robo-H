import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SpiceMarketDataGenerator:
    """
    Robot Framework library for spice-market test data: markets, merchants,
    customers, spice products, orders, deliveries, suppliers, quality tests,
    spice gift boxes and invoices.

    Generators are dynamic, derive product prices, margins, order weights,
    delivery timing, quality grades, gift box totals and invoice totals from
    linked records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${market}= | Generate Spice Market | city=Riyadh |
    | ${product}= | Generate Spice Product | spice_type=Saffron | weight_grams=50 |
    | ${order}= | Generate Spice Order | quantity_grams=500 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SPICE_TYPES = ["Saffron", "Cardamom", "Cumin", "Cinnamon", "Black Pepper", "Turmeric", "Paprika", "Cloves", "Coriander", "Sumac", "Zaatar", "Ginger", "Nutmeg", "Chili", "Star Anise", "Bay Leaves"]
    FORMS = ["Whole", "Ground", "Seeds", "Pods", "Sticks", "Powder", "Blend", "Extract", "Leaves"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    MARKET_NAMES = ["Al Noor Spice Market", "Gulf Spice House", "Saffron & Co", "Desert Spices", "Cardamom Corner", "Spice Souk", "Premium Spices", "Heritage Spices"]

    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self, dt): return dt.isoformat().replace("+00:00", "Z")
    @staticmethod
    def _person(): return f"{random.choice(SpiceMarketDataGenerator.FIRST_NAMES)} {random.choice(SpiceMarketDataGenerator.LAST_NAMES)}"
    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self, days_from_now):
        return self._now().date() + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 14)))

    @keyword("Get Spice Market Spice Types")
    def get_spice_market_spice_types(self):
        """Returns supported spice types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Spice Market Spice Types |
        """
        return list(self.SPICE_TYPES)

    @keyword("Get Spice Market Forms")
    def get_spice_market_forms(self):
        """Returns supported spice product forms.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Spice Market Forms |
        """
        return list(self.FORMS)

    @keyword("Generate Spice Market")
    def generate_spice_market(self, name=None, city=None, status=None, overrides=None):
        """Generates a spice market with counters, storage, merchants, services, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``market_id``, ``market_code``, ``name``, ``owner_name``, ``head_merchant``, ``market_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``storage_rooms_count``, ``grinding_machines``, ``merchants_count``, ``staff_count``, ``spice_types``, ``forms``, ``origins``, ``custom_blending``, ``grinding_service``, ``organic_options``, ``vacuum_packing``, ``gift_boxes``, ``delivery_service``, ``wholesale``, ``export_service``, ``lab_testing``, ``halal_certified``, ``haccp``, ``delivery_radius_km``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Spice Market |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.MARKET_NAMES)} {city}"
        record = {
            "market_id": f"spm_{secrets.token_hex(4)}", "market_code": f"SPM-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name, "owner_name": self._person(), "head_merchant": self._person(), "market_manager": self._person(), "city": city,
            "district": random.choice(self.DISTRICTS), "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}", "email": f"orders_{secrets.token_hex(3)}@spices.example.sa",
            "website": f"https://www.spices_{secrets.token_hex(2)}.example.sa",
            "branches_count": random.randint(1, 15), "storage_rooms_count": random.randint(1, 8), "grinding_machines": random.randint(1, 6),
            "merchants_count": random.randint(2, 30), "staff_count": random.randint(5, 80),
            "spice_types": random.sample(self.SPICE_TYPES, k=random.randint(8, 14)), "forms": random.sample(self.FORMS, k=random.randint(4, 8)),
            "origins": random.sample(["Saudi", "India", "Iran", "Turkey", "Vietnam", "Indonesia", "Sri Lanka", "China", "Myanmar"], k=random.randint(3, 5)),
            "custom_blending": random.choice([True, True, True, False]), "grinding_service": random.choice([True, True, True, False]),
            "organic_options": random.choice([True, True, False]), "vacuum_packing": random.choice([True, True, False]),
            "gift_boxes": random.choice([True, True, False]), "delivery_service": random.choice([True, True, False]),
            "wholesale": random.choice([True, True, False]), "export_service": random.choice([True, False]),
            "lab_testing": random.choice([True, True, False]), "halal_certified": True, "haccp": random.choice([True, True, False]),
            "delivery_radius_km": random.randint(3, 80), "opening_hours": random.choice(["08:00-23:00", "09:00-22:00", "07:00-00:00", "24 hours"]),
            "rating": round(random.uniform(4.0, 4.9), 1), "reviews_count": random.randint(10, 1400),
            "currency": "SAR", "status": status or random.choice(["open", "open", "open", "busy", "grinding", "maintenance", "closed"]),
            "notes": random.choice(["", "Custom blending", "Lab tested", "Gift boxes", "Wholesale pricing"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Spice Merchant")
    def generate_spice_merchant(self, market=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a spice merchant with specialty, certifications, experience, languages and status.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``merchant_id``, ``merchant_code``, ``market_id``, ``market_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``shift``, ``customers_served_daily``, ``blends_created``, ``rating``, ``market``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Spice Merchant |
        """
        market = market or self.generate_spice_market()
        name = name or self._person()
        record = {
            "merchant_id": f"spmer_{secrets.token_hex(4)}", "merchant_code": f"MER-{random.randint(10000, 99999)}",
            "market_id": market.get("market_id"), "market_name": market.get("name"), "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@merchant.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Saffron", "Cardamom", "Spice Blends", "Herbs", "Chili", "Cinnamon", "Arabic Spices", "Teas", "Wholesale", "Quality Control"]),
            "certifications": random.sample(["Food Safety Level 1", "Food Safety Level 2", "HACCP", "Spice Grading", "Cold Storage", "First Aid", "Organic Handling"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 30), "languages": random.sample(["Arabic", "English", "Hindi", "Urdu", "Turkish", "Persian"], k=random.randint(1, 3)),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Rotating"]), "customers_served_daily": random.randint(10, 180),
            "blends_created": random.randint(0, 120), "rating": round(random.uniform(4.1, 5.0), 1),
            "market": market, "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_shift", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Saffron expert", "Blend master", "Bilingual", "Wholesale specialist"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Spice Customer")
    def generate_spice_customer(self, market=None, name=None, customer_type=None, status=None, overrides=None):
        """Generates a customer with type, contact, preferences, order history and status.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``market_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``favorite_spice``, ``preferred_form``, ``preferred_weight_grams``, ``wholesale``, ``delivery_preferred``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``market``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Spice Customer |
        """
        market = market or self.generate_spice_market()
        name = name or self._person()
        record = {
            "customer_id": f"spcu_{secrets.token_hex(4)}", "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "market_id": market.get("market_id"), "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "customer_type": customer_type or random.choice(["Individual", "Individual", "Family", "Restaurant", "Hotel", "Caterer", "Wholesaler", "Food Producer"]),
            "city": market.get("city", random.choice(self.CITIES)), "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'North Street'])}",
            "favorite_spice": random.choice(self.SPICE_TYPES), "preferred_form": random.choice(self.FORMS),
            "preferred_weight_grams": random.choice([50, 100, 250, 500, 1000]),
            "wholesale": random.choice([True, False]), "delivery_preferred": random.choice([True, True, False]),
            "orders_count": random.randint(1, 250), "lifetime_spend": round(random.uniform(50, 18000), 2), "loyalty_points": random.randint(0, 1500),
            "market": market, "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "new", "vip", "inactive"]),
            "notes": random.choice(["", "Prefers whole spices", "No chili", "Custom blend", "Corporate account"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Spice Product")
    def generate_spice_product(self, market=None, name=None, spice_type=None, form=None, weight_grams=None, price_per_100g=None, overrides=None):
        """Generates a spice product with type, form, weight, price, total price, cost, margin and shelf life.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``spice_type`` (default ``None``): Optional spice type override; a realistic value is chosen when omitted.
        - ``form`` (default ``None``): Optional form value; the default or a generated value is used when omitted.
        - ``weight_grams`` (default ``None``): Optional weight grams value; the default or a generated value is used when omitted.
        - ``price_per_100g`` (default ``None``): Optional price per 100g value; the default or a generated value is used when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``market_id``, ``market_name``, ``name``, ``spice_type``, ``form``, ``weight_grams``, ``price_per_100g``, ``total_price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``origin``, ``grade``, ``organic``, ``packaging``, ``storage``, ``shelf_life_months``, ``prepared_date``, ``expiry_date``, ``available``, ``stock_grams``, ``units_sold_weekly``, ``market``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Spice Product |
        """
        market = market or self.generate_spice_market()
        spice_type = spice_type or random.choice(market.get("spice_types", self.SPICE_TYPES))
        form = form or random.choice(market.get("forms", self.FORMS))
        name = name or f"{spice_type} {form}"
        weight = float(weight_grams) if weight_grams is not None else random.choice([50, 100, 250, 500, 1000])
        expensive = spice_type in ("Saffron", "Cardamom", "Vanilla", "Star Anise")
        price = float(price_per_100g) if price_per_100g is not None else round(random.uniform(8, 65) if expensive else random.uniform(2, 18), 2)
        total = round(weight / 100.0 * price, 2)
        cost = round(total * random.uniform(0.55, 0.78), 2)
        record = {
            "product_id": f"spp_{secrets.token_hex(4)}", "sku": f"SPC-{random.randint(10000, 99999)}",
            "market_id": market.get("market_id"), "market_name": market.get("name"), "name": name, "spice_type": spice_type, "form": form,
            "weight_grams": weight, "price_per_100g": price, "total_price": total, "cost_price": cost,
            "margin_amount": round(total - cost, 2), "margin_percent": round((total - cost) / total * 100.0, 1) if total else 0.0,
            "origin": random.choice(market.get("origins", ["Saudi", "India", "Iran", "Turkey", "Vietnam"])),
            "grade": random.choice(["Premium", "Premium", "A", "B", "Standard"]), "organic": random.choice([True, True, False]),
            "packaging": random.choice(["Vacuum Pack", "Glass Jar", "Sealed Pouch", "Tin", "Linen Bag", "Bulk Bag"]),
            "storage": random.choice(["Cool Dry Place", "Airtight Container", "Refrigerated", "Freezer"]),
            "shelf_life_months": random.choice([6, 12, 18, 24, 36]), "prepared_date": self._date_from_days(0).isoformat(),
            "expiry_date": (self._date_from_days(0) + timedelta(days=30 * random.choice([6, 12, 18, 24, 36]))).isoformat(),
            "available": random.choice([True, True, True, False]), "stock_grams": random.randint(0, 50000),
            "units_sold_weekly": random.randint(0, 300), "market": market, "currency": market.get("currency", "SAR"),
            "status": random.choice(["fresh", "fresh", "fresh", "in_stock", "low_stock", "sold_out"]),
            "notes": random.choice(["", "Best seller", "Premium grade", "Organic", "Freshly ground"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Spice Order")
    def generate_spice_order(self, market=None, product=None, customer=None, quantity_grams=None, order_date=None, status=None, overrides=None):
        """Generates a spice order with quantity, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``quantity_grams`` (default ``None``): Optional quantity grams value; the default or a generated value is used when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``market_id``, ``market_name``, ``customer_id``, ``customer_name``, ``product_id``, ``product_name``, ``spice_type``, ``form``, ``quantity_grams``, ``price_per_100g``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``fulfillment``, ``vacuum_packed``, ``payment_method``, ``paid``, ``market``, ``product``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Spice Order |
        """
        market = market or self.generate_spice_market()
        product = product or self.generate_spice_product(market=market)
        customer = customer or self.generate_spice_customer(market=market)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        qty = float(quantity_grams) if quantity_grams is not None else random.choice([100, 250, 500, 1000, 2000])
        price = float(product.get("price_per_100g", 10.0))
        subtotal = round(qty / 100.0 * price, 2)
        discount_pct = 10 if qty >= 1000 else (5 if qty >= 500 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        delivery = round(random.choice([0, 10, 15, 20, 25]), 2)
        vat = round((subtotal - discount + delivery) * 0.15, 2)
        record = {
            "order_id": f"spo_{secrets.token_hex(4)}", "order_number": f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "market_id": market.get("market_id"), "market_name": market.get("name"), "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"), "product_id": product.get("product_id"), "product_name": product.get("name"),
            "spice_type": product.get("spice_type"), "form": product.get("form"), "quantity_grams": qty,
            "price_per_100g": price, "subtotal": subtotal, "discount_percent": discount_pct, "discount_amount": discount,
            "delivery_fee": delivery, "vat_percent": 15.0, "vat_amount": vat, "total": round(subtotal - discount + delivery + vat, 2),
            "order_date": day.isoformat(), "pickup_date": (day + timedelta(days=random.choice([0, 1, 1, 2]))).isoformat(),
            "fulfillment": random.choice(["Pickup", "Pickup", "Delivery"]), "vacuum_packed": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Bank Transfer"]), "paid": random.choice([True, True, False]),
            "market": market, "product": product, "customer": customer, "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["placed", "placed", "confirmed", "packed", "ready", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Fresh grind", "Vacuum pack separately", "Gift wrap", "Call on arrival"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Spice Delivery")
    def generate_spice_delivery(self, market=None, order=None, driver=None, delivery_date=None, status=None, overrides=None):
        """Generates a spice delivery with driver, distance, timing, fee, tip and status.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``market_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``dispatch_time``, ``distance_km``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``sealed``, ``temperature_c``, ``contactless``, ``market``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Spice Delivery |
        """
        market = market or self.generate_spice_market()
        order = order or self.generate_spice_order(market=market)
        driver = driver or self._person()
        day = date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0)
        distance = round(random.uniform(1.0, 30.0), 1)
        fee = float(order.get("delivery_fee", 15.0))
        tip = round(random.choice([0, 5, 10, 15]), 2)
        estimated = random.randint(20, 60)
        actual = max(10, estimated + random.randint(-5, 20))
        record = {
            "delivery_id": f"spd_{secrets.token_hex(4)}", "delivery_code": f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "market_id": market.get("market_id"), "order_id": order.get("order_id"), "order_number": order.get("order_number"),
            "customer_id": order.get("customer_id"), "customer_name": order.get("customer_name"), "driver_name": driver,
            "date": day.isoformat(), "dispatch_time": random.choice(["09:05", "11:10", "14:15", "17:20", "19:25"]),
            "distance_km": distance, "vehicle": random.choice(["Van", "Motorbike", "Car", "Pickup"]),
            "estimated_minutes": estimated, "actual_minutes": actual, "delivery_fee": fee, "tip": tip,
            "total_collected": round(fee + tip, 2), "on_time": actual <= estimated, "sealed": random.choice([True, True, True, False]),
            "temperature_c": round(random.uniform(18.0, 28.0), 1), "contactless": random.choice([True, True, False]),
            "market": market, "order": order, "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["assigned", "out_for_delivery", "delivered", "delivered", "delivered", "delayed", "failed", "cancelled"]),
            "notes": random.choice(["", "Keep dry", "Left with security", "Customer called", "Delivered on time"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Spice Supplier")
    def generate_spice_supplier(self, market=None, name=None, category=None, status=None, overrides=None):
        """Generates a spice supplier with category, products, lead time, quality rating and status.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``supplier_id``, ``supplier_code``, ``market_id``, ``name``, ``contact_person``, ``email``, ``phone``, ``category``, ``products_supplied``, ``city``, ``lead_time_days``, ``minimum_order_grams``, ``payment_terms``, ``delivery_fee``, ``quality_rating``, ``on_time_delivery_percent``, ``organic_certified``, ``lab_tested``, ``contract_expiry``, ``market``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Spice Supplier |
        """
        market = market or self.generate_spice_market()
        name = name or random.choice(["Heritage Spice Import", "Saffron House", "Indian Spice Co", "Gulf Spice Supply", "Anatolian Herbs", "Vietnam Pepper Co", "Local Farm Spices"])
        record = {
            "supplier_id": f"sps_{secrets.token_hex(4)}", "supplier_code": f"SUPP-{random.randint(1000, 9999)}",
            "market_id": market.get("market_id"), "name": name, "contact_person": self._person(),
            "email": f"orders_{secrets.token_hex(3)}@supplier.example.sa", "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "category": category or random.choice(["Saffron", "Whole Spices", "Ground Spices", "Herbs", "Chili & Pepper", "Blends", "Organic", "Packaging"]),
            "products_supplied": random.sample(["Saffron", "Cardamom", "Cumin", "Cinnamon", "Black Pepper", "Turmeric", "Paprika", "Sumac", "Zaatar", "Chili", "Cloves", "Nutmeg"], k=random.randint(2, 5)),
            "city": random.choice(self.CITIES), "lead_time_days": random.randint(1, 14), "minimum_order_grams": random.choice([1000, 2000, 5000, 10000, 25000]),
            "payment_terms": random.choice(["Cash", "Net 7", "Net 15", "Net 30", "Net 45"]), "delivery_fee": round(random.uniform(0, 300), 2),
            "quality_rating": round(random.uniform(3.8, 5.0), 1), "on_time_delivery_percent": round(random.uniform(78, 100), 1),
            "organic_certified": random.choice([True, True, False]), "lab_tested": random.choice([True, True, False]),
            "contract_expiry": self._date_from_days(random.randint(30, 540)).isoformat(), "market": market,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "preferred", "on_hold", "inactive"]),
            "notes": random.choice(["", "Reliable supplier", "Organic certified", "Lab tested", "Requires 2-day notice"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Spice Quality Test")
    def generate_spice_quality_test(self, market=None, product=None, inspector=None, test_date=None, status=None, overrides=None):
        """Generates a spice quality test with moisture, purity, foreign matter, score, grade, passed and status.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``market_id``, ``product_id``, ``product_name``, ``inspector_name``, ``date``, ``test_type``, ``moisture_percent``, ``purity_percent``, ``foreign_matter_percent``, ``ash_percent``, ``volatile_oil_percent``, ``microbio_ok``, ``pesticide_ok``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``batch_number``, ``photos_count``, ``market``, ``product``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Spice Quality Test |
        """
        market = market or self.generate_spice_market()
        product = product or self.generate_spice_product(market=market)
        inspector = inspector or self._person()
        day = date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0)
        moisture = round(random.uniform(5.0, 14.0), 1)
        purity = round(random.uniform(82.0, 99.8), 1)
        foreign = round(random.uniform(0.0, 3.5), 2)
        score = max(0, int(purity - foreign * 5 - max(0, moisture - 10) * 4))
        score = min(100, max(0, score))
        grade = "A" if score >= 90 else ("B" if score >= 80 else ("C" if score >= 65 else "D"))
        passed = score >= 80 and moisture <= 12.0 and foreign <= 1.5
        record = {
            "test_id": f"spt_{secrets.token_hex(4)}", "test_code": f"QT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "market_id": market.get("market_id"), "product_id": product.get("product_id"), "product_name": product.get("name"),
            "inspector_name": inspector, "date": day.isoformat(), "test_type": random.choice(["Incoming", "Batch Release", "Supplier Audit", "Moisture", "Purity", "Adulteration Screen"]),
            "moisture_percent": moisture, "purity_percent": purity, "foreign_matter_percent": foreign,
            "ash_percent": round(random.uniform(3.0, 8.0), 2), "volatile_oil_percent": round(random.uniform(0.5, 4.5), 2),
            "microbio_ok": random.choice([True, True, True, False]), "pesticide_ok": random.choice([True, True, True, False]),
            "score": score, "grade": grade, "passed": passed,
            "corrective_action": "None" if passed else random.choice(["Re-dry batch", "Re-clean batch", "Reject batch", "Retest", "Notify supplier"]),
            "batch_number": f"B-{random.randint(10000, 99999)}", "photos_count": random.randint(0, 6),
            "market": market, "product": product, "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed"]),
            "notes": random.choice(["", "Lab report filed", "Batch approved", "Supplier notified", "Retest in 2 weeks"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Spice Gift Box")
    def generate_spice_gift_box(self, market=None, customer=None, name=None, spices_count=None, price=None, order_date=None, status=None, overrides=None):
        """Generates a spice gift box with contents, weight, packaging, price, cost, margin, VAT and total.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``spices_count`` (default ``None``): Optional number of spices items; randomized when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``gift_box_id``, ``box_code``, ``market_id``, ``customer_id``, ``customer_name``, ``name``, ``spices_count``, ``spices``, ``total_weight_grams``, ``packaging``, ``includes_grinder``, ``includes_recipe_book``, ``personalized_card``, ``gift_wrap``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``payment_method``, ``paid``, ``market``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Spice Gift Box |
        """
        market = market or self.generate_spice_market()
        customer = customer or self.generate_spice_customer(market=market)
        name = name or random.choice(["Arabic Coffee Spice Box", "Saffron Gift Set", "Chef's Blend Box", "Heritage Spice Chest", "Premium Collection", "Ramadan Spice Box"])
        count = int(spices_count) if spices_count is not None else random.randint(3, 9)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        box_price = float(price) if price is not None else round(count * random.uniform(35, 95), 2)
        cost = round(box_price * random.uniform(0.45, 0.7), 2)
        vat = round(box_price * 0.15, 2)
        record = {
            "gift_box_id": f"spg_{secrets.token_hex(4)}", "box_code": f"BOX-{random.randint(10000, 99999)}",
            "market_id": market.get("market_id"), "customer_id": customer.get("customer_id"), "customer_name": customer.get("name"),
            "name": name, "spices_count": count, "spices": random.sample(self.SPICE_TYPES, k=min(count, len(self.SPICE_TYPES))),
            "total_weight_grams": count * random.choice([25, 50, 75, 100]), "packaging": random.choice(["Wooden Box", "Gift Box", "Linen Box", "Metal Tin", "Presentation Case"]),
            "includes_grinder": random.choice([True, True, False]), "includes_recipe_book": random.choice([True, False]),
            "personalized_card": random.choice([True, True, False]), "gift_wrap": random.choice([True, True, False]),
            "price": box_price, "cost_price": cost, "margin_amount": round(box_price - cost, 2),
            "margin_percent": round((box_price - cost) / box_price * 100.0, 1) if box_price else 0.0,
            "vat_percent": 15.0, "vat_amount": vat, "total": round(box_price + vat, 2),
            "order_date": day.isoformat(), "pickup_date": (day + timedelta(days=random.choice([0, 1, 2]))).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Online"]), "paid": random.choice([True, True, False]),
            "market": market, "customer": customer, "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["requested", "confirmed", "packing", "ready", "delivered", "completed", "cancelled"]),
            "notes": random.choice(["", "Gift wrap requested", "Personalized card", "Corporate gift", "Birthday gift"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Spice Market Invoice")
    def generate_spice_market_invoice(self, market=None, order=None, delivery=None, gift_box=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled spice-market invoice from orders, deliveries and gift boxes.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``delivery`` (default ``None``): Optional delivery value; the default or a generated value is used when omitted.
        - ``gift_box`` (default ``None``): Optional gift box value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``market_id``, ``market_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``market``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Spice Market Invoice |
        """
        market = market or self.generate_spice_market()
        items = []
        if order:
            items.append({"description": f"{order.get('quantity_grams', 0)} g {order.get('product_name', 'Spice')}", "quantity": 1, "unit_price": float(order.get("subtotal", 0.0))})
            if float(order.get("delivery_fee", 0.0) or 0.0) > 0:
                items.append({"description": "Order delivery", "quantity": 1, "unit_price": float(order.get("delivery_fee", 0.0))})
        if gift_box:
            items.append({"description": f"Spice gift box: {gift_box.get('name', '')}", "quantity": 1, "unit_price": float(gift_box.get("price", 0.0))})
        if delivery and not order:
            items.append({"description": f"Delivery ({delivery.get('distance_km', 0)} km)", "quantity": 1, "unit_price": float(delivery.get("delivery_fee", 0.0))})
        if not items:
            items.append({"description": "Spice market order", "quantity": 1, "unit_price": 100.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"spi_{secrets.token_hex(4)}", "invoice_number": f"INV-SPM-{random.randint(100000, 999999)}",
            "market_id": market.get("market_id"), "market_name": market.get("name"), "line_items": items, "subtotal": subtotal,
            "discount_percent": extra_pct, "discount_amount": discount, "vat_percent": 15.0, "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2), "currency": market.get("currency", "SAR"),
            "issued_at": self._iso(self._now()), "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Bank Transfer"]), "market": market,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Order included", "Gift box included", "Delivery included"]),
        }
        return self._merge_overrides(record, overrides)
