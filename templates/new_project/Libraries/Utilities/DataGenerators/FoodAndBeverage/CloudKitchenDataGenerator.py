import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CloudKitchenDataGenerator:
    """
    Robot Framework library for cloud-kitchen / delivery-only restaurant test data:
    kitchens, virtual brands, menu items, delivery zones, orders, payouts and
    inspections.

    Examples:
    | ${kitchen}= | Generate Cloud Kitchen | city=Riyadh |
    | ${brand}= | Generate Virtual Brand | kitchen=${kitchen} | cuisine=Burgers |
    | ${order}= | Generate Kitchen Order | kitchen=${kitchen} | brand=${brand} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CUISINES = ["Burgers", "Pizza", "Sushi", "Shawarma", "Grills", "Healthy Bowls", "Pasta", "Fried Chicken", "Desserts", "Breakfast", "Middle Eastern", "Asian Fusion", "Coffee", "Juices", "Sandwiches", "Salads"]
    KITCHEN_STATUSES = ["active", "active", "active", "onboarding", "busy", "paused", "suspended", "closed"]
    ORDER_STATUSES = ["placed", "accepted", "preparing", "ready_for_pickup", "picked_up", "delivered", "delivered", "cancelled", "refunded", "rejected"]
    CHANNELS = ["HungerStation", "Jahez", "Keeta", "Deliveroo", "Talabat", "Own Website", "Phone", "Walk-in"]
    EQUIPMENT_TYPES = ["Commercial Oven", "Deep Fryer", "Grill", "Walk-in Chiller", "Freezer", "Prep Table", "Dishwasher", "Exhaust Hood", "Fire Suppression System", "POS Terminal", "Order Display Screen", "Ventilation Unit"]
    INSPECTION_AREAS = ["Food Storage", "Cold Chain", "Cooking Area", "Packaging Area", "Handwashing", "Pest Control", "Waste Disposal", "Staff Hygiene", "Temperature Logs", "Allergen Labeling"]
    PAYMENT_MODES = ["Weekly Settlement", "Bi-Weekly Settlement", "Monthly Settlement", "Instant Payout"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Faisaliyah", "Al Muruj", "Al Sahafah"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    KITCHEN_NAMES = ["Kitchen Hub", "Cloud Kitchen Riyadh", "DineOut Kitchens", "Ghost Kitchen Co.", "The Commissary", "Chef's Shared Kitchen", "Food Lab", "Delivery Kitchen"]
    BRAND_NAMES = ["Fire Burger", "Pizza Cloud", "Sushi Box", "Shawarma House", "Green Bowl", "Chicken Crunch", "Pasta Point", "Morning Bites", "Sweet Cloud", "Wok Street"]
    MENU_CATEGORIES = ["Burgers", "Pizza", "Sushi", "Sides", "Salads", "Drinks", "Desserts", "Breakfast", "Sandwiches", "Combos"]
    ITEM_NAMES = ["Classic Beef Burger", "Spicy Chicken Burger", "Pepperoni Pizza", "Margherita Pizza", "Chicken Shawarma Wrap", "Beef Shawarma Plate", "Salmon Sushi Roll", "California Roll", "Caesar Salad", "Greek Salad", "French Fries", "Onion Rings", "Mozzarella Sticks", "Cola Can", "Water Bottle", "Fresh Orange Juice", "Chocolate Cake", "Cheesecake", "Chicken Tenders", "Grilled Chicken Plate", "Falafel Wrap", "Hummus with Bread"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CloudKitchenDataGenerator.FIRST_NAMES)} {random.choice(CloudKitchenDataGenerator.LAST_NAMES)}"

    @keyword("Get Kitchen Cuisines")
    def get_kitchen_cuisines(self):
        """Returns supported cloud-kitchen cuisines.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Kitchen Cuisines |
        """
        return list(self.CUISINES)

    @keyword("Get Kitchen Order Statuses")
    def get_kitchen_order_statuses(self):
        """Returns supported kitchen order lifecycle statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Kitchen Order Statuses |
        """
        return list(self.ORDER_STATUSES)

    @keyword("Generate Cloud Kitchen")
    def generate_cloud_kitchen(self, name=None, city=None, district=None, capacity_orders_day=None, status=None):
        """Generates a cloud kitchen facility with capacity, equipment, brands, licensing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``district`` (default ``None``): Optional district value; the default or a generated value is used when omitted.
        - ``capacity_orders_day`` (default ``None``): Optional capacity orders day value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``kitchen_id``, ``kitchen_code``, ``name``, ``operator_name``, ``operator_phone``, ``city``, ``district``, ``address``, ``latitude``, ``longitude``, ``area_sqm``, ``capacity_orders_day``, ``kitchen_stations``, ``virtual_brands``, ``delivery_radius_km``, ``opening_hours``, ``delivery_channels``, ``equipment``, ``cold_storage_m3``, ``grease_trap``, ``fire_suppression``, ``pest_control_contract``, ``food_license_number``, ``food_license_expiry``, ``municipality_permit``, ``civil_defense_certificate``, ``online_rating``, ``total_orders_month``, ``commission_percent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Kitchen |
        """
        city = city or random.choice(self.CITIES)
        district = district or random.choice(self.DISTRICTS)
        capacity = int(capacity_orders_day) if capacity_orders_day is not None else random.choice([80, 120, 180, 250, 350, 500, 800])
        stations = max(2, int(capacity / random.uniform(40, 80)))
        return {
            "kitchen_id": f"ck_{secrets.token_hex(4)}",
            "kitchen_code": f"CK-{city[:3].upper()}-{random.randint(100, 999)}",
            "name": name or f"{random.choice(self.KITCHEN_NAMES)} {district}",
            "operator_name": random.choice(["Kitchen Hub Co.", "Gulf Cloud Kitchens", "Shared Kitchens KSA", "Food Ventures", "Private Operator", "Franchise Group"]),
            "operator_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "district": district,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street', 'Industrial Road'])}, {district}, {city}",
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "area_sqm": round(random.uniform(120, 1200), 1),
            "capacity_orders_day": capacity,
            "kitchen_stations": stations,
            "virtual_brands": random.randint(1, max(2, stations)),
            "delivery_radius_km": round(random.uniform(4, 15), 1),
            "opening_hours": random.choice(["24/7", "09:00-02:00", "10:00-23:00", "06:00-14:00", "16:00-02:00"]),
            "delivery_channels": random.sample(self.CHANNELS, k=random.randint(2, 5)),
            "equipment": random.sample(self.EQUIPMENT_TYPES, k=random.randint(5, 10)),
            "cold_storage_m3": round(random.uniform(5, 40), 1),
            "grease_trap": random.choice([True, True, False]),
            "fire_suppression": random.choice([True, True, True, False]),
            "pest_control_contract": random.choice([True, True, False]),
            "food_license_number": f"FL-{random.randint(100000, 999999)}",
            "food_license_expiry": (date.today() + timedelta(days=random.randint(-30, 500))).isoformat(),
            "municipality_permit": f"MUN-{random.randint(10000, 99999)}",
            "civil_defense_certificate": random.choice([True, True, False]),
            "online_rating": round(random.uniform(3.7, 4.9), 1),
            "total_orders_month": random.randint(100, capacity * 28),
            "commission_percent": round(random.uniform(12, 22), 1),
            "status": status or random.choice(self.KITCHEN_STATUSES),
            "notes": random.choice(["", "Busy during dinner peak", "Expanding with new brand", "Inspection pending", "Cold storage upgrade planned", "New franchise onboarding"]),
        }

    @keyword("Generate Virtual Brand")
    def generate_virtual_brand(self, kitchen=None, cuisine=None, brand_name=None, status=None):
        """Generates a virtual delivery brand operating from a cloud kitchen.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``cuisine`` (default ``None``): Optional cuisine value; the default or a generated value is used when omitted.
        - ``brand_name`` (default ``None``): Optional brand name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``brand_id``, ``brand_code``, ``brand_name``, ``kitchen_id``, ``kitchen_name``, ``city``, ``district``, ``cuisine``, ``secondary_cuisines``, ``concept``, ``menu_items_count``, ``average_prep_minutes``, ``minimum_order``, ``delivery_fee``, ``packaging_charge``, ``vat_registered``, ``commission_percent``, ``launched_date``, ``active_channels``, ``rating``, ``reviews_count``, ``logo_url``, ``menu_url``, ``halal_certified``, ``featured``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Virtual Brand |
        """
        kitchen = kitchen or self.generate_cloud_kitchen()
        cuisine = cuisine or random.choice(self.CUISINES)
        if cuisine not in self.CUISINES:
            cuisine = random.choice(self.CUISINES)
        brand_name = brand_name or random.choice(self.BRAND_NAMES)
        launched = date.today() - timedelta(days=random.randint(5, 400))
        return {
            "brand_id": f"cvb_{secrets.token_hex(4)}",
            "brand_code": f"VB-{random.randint(1000, 9999)}",
            "brand_name": brand_name,
            "kitchen_id": kitchen.get("kitchen_id"),
            "kitchen_name": kitchen.get("name"),
            "city": kitchen.get("city"),
            "district": kitchen.get("district"),
            "cuisine": cuisine,
            "secondary_cuisines": random.sample([c for c in self.CUISINES if c != cuisine], k=min(len([c for c in self.CUISINES if c != cuisine]), random.randint(0, 2))),
            "concept": random.choice(["Single cuisine", "Multi-cuisine", "Chef-driven", "Franchise", "Combo meals", "Healthy menu"]),
            "menu_items_count": random.randint(8, 45),
            "average_prep_minutes": random.randint(8, 25),
            "minimum_order": round(random.uniform(20, 80), 2),
            "delivery_fee": round(random.uniform(0, 15), 2),
            "packaging_charge": round(random.uniform(1, 4), 2),
            "vat_registered": random.choice([True, True, False]),
            "commission_percent": round(float(kitchen.get("commission_percent", 18)), 1),
            "launched_date": launched.isoformat(),
            "active_channels": random.sample(self.CHANNELS, k=random.randint(1, min(4, len(self.CHANNELS)))),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "reviews_count": random.randint(0, 1500),
            "logo_url": f"https://cdn.cloudkitchen.example.com/brands/{secrets.token_hex(4)}.png",
            "menu_url": f"https://menu.cloudkitchen.example.com/{secrets.token_hex(3)}",
            "halal_certified": random.choice([True, True, False]),
            "featured": random.choice([False, False, True]),
            "status": status or random.choice(["active", "active", "active", "launching", "paused", "retired"]),
            "notes": random.choice(["", "Best seller on weekends", "New menu launch", "Paused for rebranding", "Breakfast-only concept", "Late-night concept"]),
        }

    @keyword("Generate Kitchen Menu Item")
    def generate_kitchen_menu_item(self, brand=None, category=None, item_name=None, price=None, status=None):
        """Generates a cloud-kitchen menu item with price, cost, margin, allergens and availability.

        Arguments:
        - ``brand`` (default ``None``): Optional brand override.
        - ``category`` (default ``None``): Category value override.
        - ``item_name`` (default ``None``): Optional item name override; a realistic value is chosen when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``menu_item_id``, ``sku``, ``item_name``, ``brand_id``, ``brand_name``, ``kitchen_id``, ``category``, ``description``, ``price``, ``cost_price``, ``currency``, ``vat_percent``, ``calories``, ``preparation_minutes``, ``serving_size``, ``allergens``, ``dietary_tags``, ``spicy_level``, ``available``, ``stock_status``, ``stock_count``, ``prepared_to_order``, ``image_url``, ``rating``, ``orders_count``, ``is_combo``, ``is_new``, ``featured``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Kitchen Menu Item |
        """
        brand = brand or self.generate_virtual_brand()
        category = category or random.choice(self.MENU_CATEGORIES)
        if category not in self.MENU_CATEGORIES:
            category = random.choice(self.MENU_CATEGORIES)
        item_name = item_name or random.choice(self.ITEM_NAMES)
        cost_price = round(float(price) * random.uniform(0.28, 0.45), 2) if price is not None else round(random.uniform(4, 65), 2)
        selling_price = round(float(price), 2) if price is not None else round(cost_price * random.uniform(2.1, 3.5), 2)
        return {
            "menu_item_id": f"cmi_{secrets.token_hex(4)}",
            "sku": f"MNU-{random.randint(10000, 99999)}",
            "item_name": item_name,
            "brand_id": brand.get("brand_id"),
            "brand_name": brand.get("brand_name"),
            "kitchen_id": brand.get("kitchen_id"),
            "category": category,
            "description": f"{item_name} prepared fresh in the cloud kitchen.",
            "price": selling_price,
            "cost_price": cost_price,
            "currency": "SAR",
            "vat_percent": 15,
            "calories": random.randint(80, 1200),
            "preparation_minutes": random.randint(5, 25),
            "serving_size": random.choice(["Single", "Regular", "Large", "Family", "Combo"]),
            "allergens": random.sample(["Gluten", "Dairy", "Eggs", "Nuts", "Soy", "Sesame", "Fish", "Shellfish", "Mustard"], k=random.randint(0, 3)),
            "dietary_tags": random.sample(["Vegetarian", "Vegan", "Halal", "Spicy", "Low Carb", "High Protein", "Contains Nuts"], k=random.randint(0, 3)),
            "spicy_level": random.choice(["none", "none", "mild", "medium", "hot"]),
            "available": random.choice([True, True, True, False]),
            "stock_status": random.choice(["in_stock", "in_stock", "in_stock", "low", "out_of_stock"]),
            "stock_count": random.randint(0, 200),
            "prepared_to_order": random.choice([True, True, False]),
            "image_url": f"https://cdn.cloudkitchen.example.com/menu/{secrets.token_hex(3)}.jpg",
            "rating": round(random.uniform(3.0, 5.0), 1),
            "orders_count": random.randint(0, 5000),
            "is_combo": "Combo" in item_name or random.choice([False, False, True]),
            "is_new": random.choice([False, False, True]),
            "featured": random.choice([False, False, False, True]),
            "status": status or random.choice(["active", "active", "active", "active", "seasonal", "unavailable", "archived"]),
            "notes": random.choice(["", "Popular item", "Check allergen labels", "Price updated", "New recipe", "Weekend special"]),
        }

    @keyword("Generate Delivery Zone")
    def generate_delivery_zone(self, kitchen=None, city=None, radius_km=None, status=None):
        """Generates a kitchen delivery zone with districts, radii, fees, timing and status.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``radius_km`` (default ``None``): Optional radius km value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``zone_id``, ``zone_code``, ``kitchen_id``, ``kitchen_name``, ``city``, ``zone_name``, ``districts``, ``radius_km``, ``minimum_order``, ``delivery_fee``, ``free_delivery_threshold``, ``average_delivery_minutes``, ``maximum_delivery_minutes``, ``peak_surcharge``, ``rain_surcharge``, ``active_hours``, ``delivery_channels``, ``drivers_available``, ``max_orders_per_hour``, ``surge_multiplier``, ``currency``, ``polygon_geojson``, ``status``, ``notes``, ``type``, ``coordinates``.

        Example:
        | ${result}= | Generate Delivery Zone |
        """
        kitchen = kitchen or self.generate_cloud_kitchen(city=city)
        city = city or kitchen.get("city")
        radius = float(radius_km) if radius_km is not None else round(random.uniform(4, 15), 1)
        return {
            "zone_id": f"cdz_{secrets.token_hex(4)}",
            "zone_code": f"ZONE-{random.randint(100, 999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "kitchen_name": kitchen.get("name"),
            "city": city,
            "zone_name": random.choice(["Central", "North", "South", "East", "West", "Downtown", "Corniche", "Business District", "Residential"]),
            "districts": random.sample(self.DISTRICTS, k=random.randint(1, 4)),
            "radius_km": radius,
            "minimum_order": round(random.uniform(25, 90), 2),
            "delivery_fee": round(random.uniform(0, 18), 2),
            "free_delivery_threshold": random.choice([0, 60, 80, 100, 120]),
            "average_delivery_minutes": random.randint(18, 55),
            "maximum_delivery_minutes": random.randint(45, 90),
            "peak_surcharge": round(random.uniform(0, 8), 2),
            "rain_surcharge": round(random.uniform(0, 10), 2),
            "active_hours": random.choice(["24/7", "10:00-02:00", "11:00-23:30", "07:00-22:00"]),
            "delivery_channels": random.sample(self.CHANNELS, k=random.randint(1, 4)),
            "drivers_available": random.randint(2, 80),
            "max_orders_per_hour": random.randint(20, 200),
            "surge_multiplier": round(random.uniform(1.0, 1.8), 2),
            "currency": "SAR",
            "polygon_geojson": {"type": "Polygon", "coordinates": [[[round(random.uniform(35, 50), 4), round(random.uniform(18, 31), 4)] for _ in range(4)]]},
            "status": status or random.choice(["active", "active", "active", "active", "peek_only", "paused", "expired"]),
            "notes": random.choice(["", "High demand on weekends", "Traffic delays in peak hours", "New zone expansion", "Limited drivers at night"]),
        }

    @keyword("Generate Kitchen Order")
    def generate_kitchen_order(self, kitchen=None, brand=None, items_count=None, days_from_now=None, status=None):
        """Generates a delivery order with items, fees, VAT, timing, channel and status.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``brand`` (default ``None``): Optional brand override.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``kitchen_id``, ``kitchen_name``, ``brand_id``, ``brand_name``, ``city``, ``customer_name``, ``customer_phone``, ``delivery_address``, ``channel``, ``items``, ``items_count``, ``subtotal``, ``packaging_charge``, ``delivery_fee``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``order_time``, ``promised_prep_minutes``, ``promised_delivery_minutes``, ``actual_prep_minutes``, ``actual_delivery_minutes``, ``driver_name``, ``driver_phone``, ``delivery_zone``, ``cutlery_requested``, ``promo_code``, ``rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Kitchen Order |
        """
        kitchen = kitchen or self.generate_cloud_kitchen()
        brand = brand or self.generate_virtual_brand(kitchen=kitchen)
        if brand.get("kitchen_id") is None:
            brand["kitchen_id"] = kitchen.get("kitchen_id")
        items_count = int(items_count) if items_count is not None else random.randint(1, 6)
        menu = [self.generate_kitchen_menu_item(brand=brand) for _ in range(items_count)]
        subtotal = round(sum(float(item["price"]) * random.randint(1, 3) for item in menu), 2)
        packaging = round(random.uniform(1, 8), 2)
        delivery_fee = round(random.uniform(0, 18), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal + packaging + delivery_fee - discount + vat, 2)
        order_time = self._now() - timedelta(minutes=random.randint(0, 240)) if days_from_now is None else self._now() + timedelta(days=int(days_from_now), hours=random.randint(-8, 8))
        prep = random.randint(8, 25)
        delivery = random.randint(15, 45)
        status_value = status or random.choice(self.ORDER_STATUSES)
        return {
            "order_id": f"cko_{secrets.token_hex(5)}",
            "order_number": f"CK-{order_time.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "kitchen_name": kitchen.get("name"),
            "brand_id": brand.get("brand_id"),
            "brand_name": brand.get("brand_name"),
            "city": kitchen.get("city"),
            "customer_name": self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {random.choice(self.DISTRICTS)}, {kitchen.get('city')}",
            "channel": random.choice(self.CHANNELS),
            "items": menu,
            "items_count": len(menu),
            "subtotal": subtotal,
            "packaging_charge": packaging,
            "delivery_fee": delivery_fee,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash on Delivery", "STC Pay", "Wallet"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded", "failed"]),
            "order_time": self._iso(order_time),
            "promised_prep_minutes": prep,
            "promised_delivery_minutes": delivery,
            "actual_prep_minutes": prep + random.randint(-3, 12) if status_value in ("picked_up", "delivered") else None,
            "actual_delivery_minutes": delivery + random.randint(-5, 20) if status_value == "delivered" else None,
            "driver_name": self._person() if status_value in ("picked_up", "delivered") else None,
            "driver_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if status_value in ("picked_up", "delivered") else None,
            "delivery_zone": random.choice(self.DISTRICTS),
            "cutlery_requested": random.choice([True, False]),
            "promo_code": random.choice([None, None, None, "WELCOME10", "FREEDEL", "SAVE15"]),
            "rating": random.randint(1, 5) if status_value == "delivered" and random.random() < 0.5 else None,
            "status": status_value,
            "notes": random.choice(["", "No onions", "Extra sauce", "Call on arrival", "Leave at door", "Allergy: nuts"]),
            "created_at": self._iso(order_time),
        }

    @keyword("Generate Kitchen Payout")
    def generate_kitchen_payout(self, kitchen=None, period_days=None, status=None):
        """Generates a cloud-kitchen settlement payout with gross sales, commission, fees and net amount.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``period_days`` (default ``None``): Optional number of days covered by the report.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``payout_id``, ``payout_number``, ``kitchen_id``, ``kitchen_name``, ``operator_name``, ``period_start``, ``period_end``, ``period_days``, ``gross_sales``, ``commission_percent``, ``commission_amount``, ``payment_processing_fees``, ``refunds``, ``promotional_discounts``, ``adjustments``, ``net_payout``, ``currency``, ``orders_count``, ``delivered_orders``, ``cancelled_orders``, ``average_order_value``, ``payment_mode``, ``bank_name``, ``iban``, ``payout_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Kitchen Payout |
        """
        kitchen = kitchen or self.generate_cloud_kitchen()
        days = int(period_days) if period_days is not None else random.choice([7, 14, 30])
        gross = round(random.uniform(20000, 350000), 2)
        commission_rate = float(kitchen.get("commission_percent", 18))
        commission = round(gross * commission_rate / 100.0, 2)
        payment_fees = round(gross * random.uniform(0.01, 0.025), 2)
        refunds = round(gross * random.uniform(0.0, 0.03), 2)
        promotions = round(gross * random.uniform(0.0, 0.05), 2)
        adjustments = round(random.uniform(-2000, 4000), 2)
        net = round(gross - commission - payment_fees - refunds - promotions + adjustments, 2)
        start = date.today() - timedelta(days=days)
        return {
            "payout_id": f"ckp_{secrets.token_hex(4)}",
            "payout_number": f"PO-{date.today().year}-{random.randint(10000, 99999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "kitchen_name": kitchen.get("name"),
            "operator_name": kitchen.get("operator_name"),
            "period_start": start.isoformat(),
            "period_end": date.today().isoformat(),
            "period_days": days,
            "gross_sales": gross,
            "commission_percent": commission_rate,
            "commission_amount": commission,
            "payment_processing_fees": payment_fees,
            "refunds": refunds,
            "promotional_discounts": promotions,
            "adjustments": adjustments,
            "net_payout": net,
            "currency": "SAR",
            "orders_count": random.randint(50, 4000),
            "delivered_orders": random.randint(50, 4000),
            "cancelled_orders": random.randint(0, 150),
            "average_order_value": round(gross / max(1, random.randint(50, 4000)), 2),
            "payment_mode": random.choice(self.PAYMENT_MODES),
            "bank_name": random.choice(["Al Rajhi Bank", "SNB", "Riyad Bank", "SAB", "Alinma Bank", "Bank Albilad"]),
            "iban": f"SA{random.randint(10, 99)}{''.join(random.choices('0123456789', k=18))}",
            "payout_date": (date.today() + timedelta(days=random.choice([0, 1, 2, 5, 7]))).isoformat(),
            "status": status or random.choice(["calculated", "pending", "approved", "processing", "paid", "paid", "paid", "on_hold"]),
            "notes": random.choice(["", "Promotion campaign applied", "Pending bank confirmation", "Refund adjustment included", "Quarterly bonus applied"]),
        }

    @keyword("Generate Kitchen Inspection")
    def generate_kitchen_inspection(self, kitchen=None, inspector_name=None, days_from_now=None, status=None):
        """Generates a food-safety inspection with scores, findings, actions and status.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``inspector_name`` (default ``None``): Optional inspector name override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_number``, ``kitchen_id``, ``kitchen_name``, ``city``, ``address``, ``inspection_date``, ``inspection_time``, ``inspection_type``, ``authority``, ``inspector_name``, ``inspector_badge``, ``score``, ``grade``, ``passed``, ``findings``, ``findings_count``, ``critical_count``, ``major_count``, ``minor_count``, ``temperature_logs_complete``, ``cold_storage_temp_c``, ``hot_holding_temp_c``, ``re_inspection_required``, ``re_inspection_date``, ``photos_count``, ``report_url``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Kitchen Inspection |
        """
        kitchen = kitchen or self.generate_cloud_kitchen()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-30, -7, 0, 1, 3, 7, 14]))
        score = random.randint(62, 100)
        grade = "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 70 else "D"
        findings = []
        for area in random.sample(self.INSPECTION_AREAS, k=random.randint(1, 4)):
            findings.append({
                "area": area,
                "severity": random.choice(["minor", "minor", "major", "critical"]) if score < 95 else "minor",
                "finding": random.choice(["Improper storage", "Temperature log missing", "Cleaning needed", "Labeling issue", "Staff hygiene reminder", "Expired item found", "Handwashing sink blocked", "Waste bin uncovered"]),
                "corrective_action_due_days": random.choice([0, 1, 3, 7, 14]),
            })
        passed = score >= 70 and all(f["severity"] != "critical" for f in findings)
        return {
            "inspection_id": f"ckin_{secrets.token_hex(4)}",
            "inspection_number": f"INSP-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "kitchen_name": kitchen.get("name"),
            "city": kitchen.get("city"),
            "address": kitchen.get("address"),
            "inspection_date": day.isoformat(),
            "inspection_time": random.choice(["08:00", "09:00", "10:00", "11:00", "13:00", "14:00", "16:00"]),
            "inspection_type": random.choice(["Routine", "Follow-up", "Complaint Investigation", "Annual License Renewal", "Sudden Inspection", "Pre-Opening"]),
            "authority": random.choice(["Saudi Food and Drug Authority", "Municipality", "Ministry of Health", "Civil Defense"]),
            "inspector_name": inspector_name or self._person(),
            "inspector_badge": f"INS-{random.randint(1000, 9999)}",
            "score": score,
            "grade": grade,
            "passed": passed,
            "findings": findings,
            "findings_count": len(findings),
            "critical_count": sum(1 for f in findings if f["severity"] == "critical"),
            "major_count": sum(1 for f in findings if f["severity"] == "major"),
            "minor_count": sum(1 for f in findings if f["severity"] == "minor"),
            "temperature_logs_complete": random.choice([True, True, False]),
            "cold_storage_temp_c": round(random.uniform(-20, 6), 1),
            "hot_holding_temp_c": round(random.uniform(58, 72), 1),
            "re_inspection_required": not passed or random.choice([False, False, True]),
            "re_inspection_date": (day + timedelta(days=random.choice([3, 7, 14, 30]))).isoformat() if not passed or random.random() < 0.4 else None,
            "photos_count": random.randint(0, 12),
            "report_url": f"https://inspections.example.sa/report/{secrets.token_hex(4)}.pdf",
            "status": status or ("completed" if day <= date.today() else random.choice(["scheduled", "scheduled", "confirmed"])),
            "notes": random.choice(["", "Improvement seen since last visit", "Follow-up required for cold storage", "Staff training recommended", "Excellent hygiene practices"]),
        }
