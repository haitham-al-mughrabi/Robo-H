import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FarmersMarketDataGenerator:
    """
    Robot Framework library for farmers-market test data: markets, vendors,
    stalls, products, stall bookings, visitors, events, permits and invoices.

    Every generator is dynamic, reconciles fees/totals from related records and
    accepts optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${market}= | Generate Farmers Market | city=Riyadh | day_of_week=Friday |
    | ${vendor}= | Generate Market Vendor | stall_type=Honey |
    | ${booking}= | Generate Stall Booking | weeks=4 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    STALL_TYPES = ["Produce", "Dairy", "Bakery", "Honey", "Meat", "Flowers", "Crafts", "Prepared Food", "Coffee", "Seafood", "Spices", "Eggs"]
    PRODUCT_CATEGORIES = ["Fruits", "Vegetables", "Bread & Pastries", "Cheese", "Honey & Jam", "Dates", "Meat & Poultry", "Flowers", "Handicrafts", "Ready Meals", "Coffee Beans", "Spices"]
    MARKET_TYPES = ["Weekly Market", "Farmers Market", "Organic Market", "Night Market", "Craft & Food Market", "Artisan Market", "Seasonal Market"]
    EVENT_TYPES = ["Harvest Festival", "Kids Farm Day", "Cooking Demo", "Honey Tasting", "Local Food Fair", "Date Festival", "Chef Market Tour"]
    PERMIT_TYPES = ["Vendor Stall Permit", "Food Handling Permit", "Organic Certification", "Craft Vendor Permit", "Seasonal Permit"]
    DAYS = ["Thursday", "Friday", "Saturday", "Sunday", "Wednesday", "Weekend"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Old Town", "Diplomatic Quarter"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    MARKET_NAMES = ["Fresh Market", "Farmers Corner", "Local Harvest", "Green Market", "Weekend Market", "Al Waha Market", "Artisan Market", "Street Market"]
    VENDOR_NAMES = ["Al Noor Farm", "Green Valley", "Desert Honey", "Family Bakery", "Oasis Dairy", "Golden Dates", "Bloom Flowers", "Gulf Coffee", "Handmade Corner"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(FarmersMarketDataGenerator.FIRST_NAMES)} {random.choice(FarmersMarketDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Farmers Market Stall Types")
    def get_farmers_market_stall_types(self):
        """Returns supported market stall types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Farmers Market Stall Types |
        """
        return list(self.STALL_TYPES)

    @keyword("Get Farmers Market Product Categories")
    def get_farmers_market_product_categories(self):
        """Returns supported market product categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Farmers Market Product Categories |
        """
        return list(self.PRODUCT_CATEGORIES)

    @keyword("Get Farmers Market Event Types")
    def get_farmers_market_event_types(self):
        """Returns supported market event types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Farmers Market Event Types |
        """
        return list(self.EVENT_TYPES)

    @keyword("Generate Farmers Market")
    def generate_farmers_market(self, name=None, city=None, day_of_week=None, status=None, overrides=None):
        """Generates a farmers market with location, days, stalls, vendors, services and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``day_of_week`` (default ``None``): Optional day of week value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``market_id``, ``market_code``, ``name``, ``operator_name``, ``manager_name``, ``market_type``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``day_of_week``, ``opening_hours``, ``stalls_count``, ``stall_types``, ``vendors_count``, ``products_categories``, ``stall_fee_weekly``, ``corner_stall_fee_weekly``, ``vendor_permit_fee``, ``visitors_capacity``, ``parking_spaces``, ``indoor``, ``live_cooking_area``, ``kids_area``, ``seating_area``, ``atm``, ``wheelchair_accessible``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Farmers Market |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.MARKET_NAMES)} {city}"
        day_of_week = day_of_week or random.choice(self.DAYS)
        stalls = random.randint(15, 120)
        record = {
            "market_id": f"fmk_{secrets.token_hex(4)}",
            "market_code": f"FMK-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "operator_name": self._person(),
            "manager_name": self._person(),
            "market_type": random.choice(self.MARKET_TYPES),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@farmersmarket.example.sa",
            "website": f"https://www.market_{secrets.token_hex(2)}.example.sa",
            "day_of_week": day_of_week,
            "opening_hours": random.choice(["07:00-14:00", "08:00-15:00", "16:00-23:00", "09:00-17:00", "06:30-12:30"]),
            "stalls_count": stalls,
            "stall_types": random.sample(self.STALL_TYPES, k=random.randint(5, 10)),
            "vendors_count": random.randint(10, stalls),
            "products_categories": random.sample(self.PRODUCT_CATEGORIES, k=random.randint(5, 9)),
            "stall_fee_weekly": round(random.uniform(200, 650), 2),
            "corner_stall_fee_weekly": round(random.uniform(400, 1100), 2),
            "vendor_permit_fee": round(random.uniform(100, 400), 2),
            "visitors_capacity": random.randint(500, 5000),
            "parking_spaces": random.randint(30, 250),
            "indoor": random.choice([False, False, True]),
            "live_cooking_area": random.choice([True, True, False]),
            "kids_area": random.choice([True, False]),
            "seating_area": random.choice([True, True, False]),
            "atm": random.choice([True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "staff_count": random.randint(5, 40),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(20, 2500),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "seasonal", "closed"]),
            "notes": random.choice(["", "Local farms only", "Family friendly", "Live cooking demos", "Pet friendly market"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Market Vendor")
    def generate_market_vendor(self, market=None, vendor_name=None, stall_type=None, status=None, overrides=None):
        """Generates a market vendor profile with stall type, products, certifications and rating.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``vendor_name`` (default ``None``): Optional vendor name override; a realistic value is chosen when omitted.
        - ``stall_type`` (default ``None``): Optional stall type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``vendor_id``, ``vendor_code``, ``market_id``, ``market_name``, ``vendor_name``, ``owner_name``, ``stall_type``, ``products``, ``phone``, ``email``, ``city``, ``local_farm``, ``organic_certified``, ``food_safety_certified``, ``family_business``, ``years_in_market``, ``stall_preference``, ``weekly_sales_target``, ``rating``, ``market``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Market Vendor |
        """
        market = market or self.generate_farmers_market()
        vendor_name = vendor_name or f"{random.choice(self.VENDOR_NAMES)} {random.randint(1, 30)}"
        stall_type = stall_type or random.choice(self.STALL_TYPES)
        record = {
            "vendor_id": f"fmv_{secrets.token_hex(4)}",
            "vendor_code": f"VND-{random.randint(10000, 99999)}",
            "market_id": market.get("market_id"),
            "market_name": market.get("name"),
            "vendor_name": vendor_name,
            "owner_name": self._person(),
            "stall_type": stall_type,
            "products": random.sample(self.PRODUCT_CATEGORIES, k=random.randint(1, 4)),
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"vendor_{secrets.token_hex(3)}@vendor.example.sa",
            "city": market.get("city", random.choice(self.CITIES)),
            "local_farm": random.choice([True, True, False]),
            "organic_certified": random.choice([False, False, True]),
            "food_safety_certified": stall_type in ("Dairy", "Bakery", "Meat", "Prepared Food", "Seafood") and random.choice([True, True, False]),
            "family_business": random.choice([True, True, False]),
            "years_in_market": random.randint(1, 15),
            "stall_preference": random.choice(["Corner", "Center", "Entrance", "Near parking", "Near seating"]),
            "weekly_sales_target": round(random.uniform(1500, 15000), 2),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "market": market,
            "status": status or random.choice(["active", "active", "active", "pending_permit", "on_hold", "inactive"]),
            "notes": random.choice(["", "Family farm", "Offers samples", "Accepts cards", "Seasonal produce"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Market Stall")
    def generate_market_stall(self, market=None, vendor=None, stall_type=None, size_m=None, status=None, overrides=None):
        """Generates a market stall with size, location, amenities, weekly fee and status.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``vendor`` (default ``None``): Optional vendor value; the default or a generated value is used when omitted.
        - ``stall_type`` (default ``None``): Optional stall type override; a realistic value is chosen when omitted.
        - ``size_m`` (default ``None``): Optional size m value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``stall_id``, ``stall_code``, ``market_id``, ``market_name``, ``vendor_id``, ``vendor_name``, ``stall_type``, ``stall_number``, ``location``, ``size_m``, ``size_sqm``, ``table_included``, ``power_outlet``, ``water_access``, ``shelter``, ``storage_space``, ``weekly_fee``, ``deposit``, ``corner_stall``, ``market``, ``vendor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Market Stall |
        """
        market = market or self.generate_farmers_market()
        vendor = vendor or self.generate_market_vendor(market=market)
        stall_type = stall_type or vendor.get("stall_type", random.choice(self.STALL_TYPES))
        size = float(size_m) if size_m is not None else random.choice([2.0, 3.0, 4.0, 5.0, 6.0, 8.0])
        corner = random.choice([True, False])
        fee = float(market.get("corner_stall_fee_weekly" if corner else "stall_fee_weekly", 400.0))
        record = {
            "stall_id": f"fms_{secrets.token_hex(4)}",
            "stall_code": f"ST-{random.randint(10, 250)}",
            "market_id": market.get("market_id"),
            "market_name": market.get("name"),
            "vendor_id": vendor.get("vendor_id"),
            "vendor_name": vendor.get("vendor_name"),
            "stall_type": stall_type,
            "stall_number": f"{random.choice('ABCDEFGH')}-{random.randint(1, 60)}",
            "location": random.choice(["Entrance", "Corner", "Center aisle", "Near seating", "Near parking", "Covered area"]),
            "size_m": size,
            "size_sqm": round(size * 2.5, 1),
            "table_included": random.choice([True, True, False]),
            "power_outlet": random.choice([True, True, False]),
            "water_access": random.choice([False, False, True]),
            "shelter": random.choice([True, True, False]),
            "storage_space": random.choice([False, False, True]),
            "weekly_fee": round(fee, 2),
            "deposit": round(fee * 2, 2),
            "corner_stall": corner,
            "market": market,
            "vendor": vendor,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "reserved", "occupied", "occupied", "maintenance"]),
            "notes": random.choice(["", "Great foot traffic", "Shaded stall", "Next to seating", "End unit"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Market Product")
    def generate_market_product(self, market=None, vendor=None, category=None, price_per_kg=None, unit=None, status=None, overrides=None):
        """Generates a market product with category, unit, price, origin, stock and organic flag.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``vendor`` (default ``None``): Optional vendor value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``price_per_kg`` (default ``None``): Optional price per kg value; the default or a generated value is used when omitted.
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``product_id``, ``product_code``, ``market_id``, ``vendor_id``, ``vendor_name``, ``name``, ``category``, ``unit``, ``price_per_unit``, ``price_per_kg``, ``stock_quantity``, ``minimum_order_quantity``, ``origin``, ``organic``, ``seasonal``, ``harvest_date``, ``shelf_life_days``, ``packaging``, ``samples_available``, ``vendor``, ``market``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Market Product |
        """
        market = market or self.generate_farmers_market()
        vendor = vendor or self.generate_market_vendor(market=market)
        category = category or random.choice(vendor.get("products", self.PRODUCT_CATEGORIES))
        unit = unit or random.choice(["kg", "piece", "bunch", "box", "litre", "jar", "bag"])
        price = round(float(price_per_kg) if price_per_kg is not None else random.uniform(8, 180), 2)
        stock = random.randint(0, 250)
        record = {
            "product_id": f"fmp_{secrets.token_hex(4)}",
            "product_code": f"SKU-{random.randint(100000, 999999)}",
            "market_id": market.get("market_id"),
            "vendor_id": vendor.get("vendor_id"),
            "vendor_name": vendor.get("vendor_name"),
            "name": random.choice(["Medjool Dates", "Sukkari Dates", "Organic Tomatoes", "Fresh Labneh", "Sourdough Loaf", "Wildflower Honey", "Local Strawberries", "Fresh Mint", "Farm Eggs", "Saffron", "Arabic Coffee Beans", "Handmade Soap"]),
            "category": category,
            "unit": unit,
            "price_per_unit": price,
            "price_per_kg": price if unit == "kg" else round(price * random.uniform(2, 8), 2),
            "stock_quantity": stock,
            "minimum_order_quantity": random.choice([1, 2, 5, 10]),
            "origin": random.choice(["AlUla", "Al Qassim", "Taif", "Jazan", "Asir", "Al Ahsa", "Riyadh outskirts", "Local farm"]),
            "organic": random.choice([True, True, False]),
            "seasonal": random.choice([True, True, False]),
            "harvest_date": self._date_from_days(-random.randint(0, 10)).isoformat(),
            "shelf_life_days": random.choice([3, 5, 7, 14, 30, 90, 180]),
            "packaging": random.choice(["Plastic-free", "Reusable box", "Paper bag", "Glass jar", "Bulk", "Basket"]),
            "samples_available": random.choice([True, True, False]),
            "vendor": vendor,
            "market": market,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["in_stock", "in_stock", "in_stock", "low_stock", "out_of_stock", "seasonal"]),
            "notes": random.choice(["", "Fresh harvest", "Organic certified", "Limited quantity", "Customer favorite"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Stall Booking")
    def generate_stall_booking(self, market=None, stall=None, vendor=None, weeks=None, start_date=None, status=None, overrides=None):
        """Generates a stall booking with duration, fee, discount, VAT, total and deposit.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``stall`` (default ``None``): Optional stall value; the default or a generated value is used when omitted.
        - ``vendor`` (default ``None``): Optional vendor value; the default or a generated value is used when omitted.
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``market_id``, ``market_name``, ``stall_id``, ``stall_number``, ``vendor_id``, ``vendor_name``, ``start_date``, ``end_date``, ``weeks``, ``weekly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``deposit``, ``balance_due``, ``payment_method``, ``power_requested``, ``market``, ``stall``, ``vendor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Stall Booking |
        """
        market = market or self.generate_farmers_market()
        stall = stall or self.generate_market_stall(market=market)
        vendor = vendor or stall.get("vendor") or self.generate_market_vendor(market=market)
        duration = int(weeks) if weeks is not None else random.choice([1, 2, 4, 8, 12, 26])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        weekly = float(stall.get("weekly_fee", 400.0))
        subtotal = round(weekly * duration, 2)
        discount_pct = 10 if duration >= 12 else (5 if duration >= 4 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = float(stall.get("deposit", weekly * 2))
        record = {
            "booking_id": f"fmb_{secrets.token_hex(4)}",
            "booking_reference": f"STB-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "market_id": market.get("market_id"),
            "market_name": market.get("name"),
            "stall_id": stall.get("stall_id"),
            "stall_number": stall.get("stall_number"),
            "vendor_id": vendor.get("vendor_id"),
            "vendor_name": vendor.get("vendor_name"),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(weeks=duration)).isoformat(),
            "weeks": duration,
            "weekly_fee": weekly,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": total,
            "deposit": deposit,
            "balance_due": round(max(0.0, total - deposit), 2),
            "payment_method": random.choice(["Card", "Bank Transfer", "Cash", "Online"]),
            "power_requested": bool(stall.get("power_outlet")),
            "market": market,
            "stall": stall,
            "vendor": vendor,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["pending", "confirmed", "confirmed", "active", "completed", "cancelled"]),
            "notes": random.choice(["", "Corner placement requested", "Long-term vendor", "Deposit paid", "Power cable needed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Market Visitor")
    def generate_market_visitor(self, market=None, name=None, status=None, overrides=None):
        """Generates a market visitor profile with preferences, visits and loyalty points.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_code``, ``market_id``, ``market_name``, ``name``, ``email``, ``phone``, ``visitor_type``, ``preferred_categories``, ``visits_count``, ``loyalty_points``, ``preferred_day``, ``preferred_time``, ``market``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Market Visitor |
        """
        market = market or self.generate_farmers_market()
        name = name or self._person()
        record = {
            "visitor_id": f"fmvis_{secrets.token_hex(4)}",
            "visitor_code": f"VIS-{random.randint(100000, 999999)}",
            "market_id": market.get("market_id"),
            "market_name": market.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@visitor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "visitor_type": random.choice(["Local", "Family", "Foodie", "Tourist", "Chef", "Student"]),
            "preferred_categories": random.sample(self.PRODUCT_CATEGORIES, k=random.randint(1, 4)),
            "visits_count": random.randint(0, 60),
            "loyalty_points": random.randint(0, 1500),
            "preferred_day": random.choice(self.DAYS),
            "preferred_time": random.choice(["Early morning", "Morning", "Afternoon", "Evening"]),
            "market": market,
            "status": status or random.choice(["active", "active", "active", "inactive"]),
            "notes": random.choice(["", "Buys organic produce", "Loves fresh bread", "Attends cooking demos", "Family weekly visit"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Market Event")
    def generate_market_event(self, market=None, event_type=None, start_date=None, capacity=None, status=None, overrides=None):
        """Generates a market event with schedule, capacity, activities, entry fee and vendors.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``market_id``, ``market_name``, ``title``, ``event_type``, ``date``, ``start_time``, ``duration_hours``, ``capacity``, ``registered_count``, ``entry_fee``, ``vendors_participating``, ``activities``, ``stage_area``, ``market``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Market Event |
        """
        market = market or self.generate_farmers_market()
        event_type = event_type or random.choice(self.EVENT_TYPES)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        cap = int(capacity) if capacity is not None else random.randint(100, 800)
        fee = 0.0 if event_type in ("Harvest Festival", "Kids Farm Day", "Local Food Fair") else round(random.uniform(15, 60), 2)
        record = {
            "event_id": f"fme_{secrets.token_hex(4)}",
            "event_code": f"EV-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "market_id": market.get("market_id"),
            "market_name": market.get("name"),
            "title": f"{event_type} at {market.get('name', 'Farmers Market')}",
            "event_type": event_type,
            "date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "16:00", "18:00"]),
            "duration_hours": random.choice([3, 4, 5, 6]),
            "capacity": cap,
            "registered_count": random.randint(0, cap),
            "entry_fee": fee,
            "vendors_participating": random.randint(5, int(market.get("vendors_count", 30) or 30)),
            "activities": random.sample(["Live cooking", "Tasting stations", "Kids crafts", "Farm tours", "Live music", "Chef demo", "Petting zoo"], k=random.randint(2, 5)),
            "stage_area": random.choice([True, False]),
            "market": market,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["planned", "open", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Family friendly", "Free entry", "Rain plan indoors", "Local chefs attending"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Market Vendor Permit")
    def generate_market_vendor_permit(self, market=None, vendor=None, permit_type=None, start_date=None, status=None, overrides=None):
        """Generates a market vendor permit with type, number, fees, expiry and requirements.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``vendor`` (default ``None``): Optional vendor value; the default or a generated value is used when omitted.
        - ``permit_type`` (default ``None``): Optional permit type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``market_id``, ``market_name``, ``vendor_id``, ``vendor_name``, ``permit_type``, ``issue_date``, ``expiry_date``, ``duration_days``, ``permit_fee``, ``vat_amount``, ``total``, ``inspection_passed``, ``documents_required``, ``market``, ``vendor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Market Vendor Permit |
        """
        market = market or self.generate_farmers_market()
        vendor = vendor or self.generate_market_vendor(market=market)
        permit_type = permit_type or random.choice(self.PERMIT_TYPES)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = random.choice([30, 90, 180, 365])
        fee = float(market.get("vendor_permit_fee", 250.0))
        record = {
            "permit_id": f"fmpm_{secrets.token_hex(4)}",
            "permit_number": f"PERMIT-{random.randint(100000, 999999)}",
            "market_id": market.get("market_id"),
            "market_name": market.get("name"),
            "vendor_id": vendor.get("vendor_id"),
            "vendor_name": vendor.get("vendor_name"),
            "permit_type": permit_type,
            "issue_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "permit_fee": fee,
            "vat_amount": round(fee * 0.15, 2),
            "total": round(fee * 1.15, 2),
            "inspection_passed": random.choice([True, True, False]),
            "documents_required": random.sample(["Commercial registration", "Food safety certificate", "ID copy", "Insurance", "Organic certificate"], k=random.randint(2, 4)),
            "market": market,
            "vendor": vendor,
            "currency": market.get("currency", "SAR"),
            "status": status or random.choice(["applied", "under_review", "approved", "active", "expired", "suspended"]),
            "notes": random.choice(["", "Renewal reminder sent", "Food inspection scheduled", "Documents complete"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Farmers Market Invoice")
    def generate_farmers_market_invoice(self, market=None, booking=None, permit=None, penalty=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled farmers-market invoice from stall bookings, permits and penalties.

        Arguments:
        - ``market`` (default ``None``): Optional market value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``permit`` (default ``None``): Optional permit value; the default or a generated value is used when omitted.
        - ``penalty`` (default ``None``): Optional penalty value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``market_id``, ``market_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``market``, ``booking``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Farmers Market Invoice |
        """
        market = market or self.generate_farmers_market()
        items = []
        if booking:
            items.append({"description": f"Stall {booking.get('stall_number', '')} booking ({booking.get('weeks', 1)} weeks)", "quantity": 1, "unit_price": float(booking.get("subtotal", 0.0))})
        if permit:
            items.append({"description": f"{permit.get('permit_type', 'Vendor permit')}", "quantity": 1, "unit_price": float(permit.get("permit_fee", 0.0))})
        if penalty:
            items.append({"description": f"Late/cleanup penalty: {penalty.get('reason', 'violation')}", "quantity": 1, "unit_price": float(penalty.get("amount", 0.0))})
        if not items:
            items.append({"description": "Weekly stall fee", "quantity": 1, "unit_price": float(market.get("stall_fee_weekly", 400.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"fmi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-FMK-{random.randint(100000, 999999)}",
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
            "payment_method": random.choice(["Card", "Bank Transfer", "Cash", "Online"]),
            "market": market,
            "booking": booking,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Vendor discount applied", "Permit fee included"]),
        }
        return self._merge_overrides(record, overrides)
