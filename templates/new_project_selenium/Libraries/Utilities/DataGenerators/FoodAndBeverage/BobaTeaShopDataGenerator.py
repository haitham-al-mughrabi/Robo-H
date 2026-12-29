import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BobaTeaShopDataGenerator:
    """
    Robot Framework library for bubble-tea shop test data: shops, branches, menu
    items, toppings, recipes, customers, orders, memberships, catering orders
    and invoices.

    Generators are dynamic, derive recipe costs, drink pricing and order totals
    from linked menu records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${shop}= | Generate Bubble Tea Shop | city=Riyadh |
    | ${item}= | Generate Bubble Tea Menu Item | size=Large |
    | ${order}= | Generate Bubble Tea Order | quantity=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BASE_FLAVORS = ["Classic Milk Tea", "Jasmine Green Milk Tea", "Thai Milk Tea", "Matcha Latte", "Taro Milk Tea", "Brown Sugar Boba", "Oolong Milk Tea", "Mango Fruit Tea", "Lychee Green Tea", "Passion Fruit Tea", "Strawberry Smoothie", "Wintermelon Tea"]
    TOPPINGS = ["Tapioca Pearls", "Popping Boba", "Grass Jelly", "Aloe Vera", "Cheese Foam", "Pudding", "Red Bean", "Coconut Jelly", "Crystal Boba", "Oreo Crumbs"]
    SIZES = {"Small": 0.8, "Medium": 1.0, "Large": 1.2, "Extra Large": 1.35}
    SUGAR_LEVELS = ["0%", "25%", "50%", "75%", "100%"]
    ICE_LEVELS = ["No Ice", "Less Ice", "Regular Ice", "Extra Ice"]
    TIERS = {"Green": 0.0, "Silver": 49.0, "Gold": 99.0, "VIP": 199.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "University District"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SHOP_NAMES = ["Boba House", "Tea & Pearls", "Bubble Bar", "Milk Tea Lab", "Pearl Cup", "Sweet Sip", "Boba Corner", "Tapioca Co"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BobaTeaShopDataGenerator.FIRST_NAMES)} {random.choice(BobaTeaShopDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Bubble Tea Base Flavors")
    def get_bubble_tea_base_flavors(self):
        """Returns supported bubble-tea base flavors.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bubble Tea Base Flavors |
        """
        return list(self.BASE_FLAVORS)

    @keyword("Get Bubble Tea Toppings")
    def get_bubble_tea_toppings(self):
        """Returns supported bubble-tea toppings.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bubble Tea Toppings |
        """
        return list(self.TOPPINGS)

    @keyword("Generate Bubble Tea Shop")
    def generate_bubble_tea_shop(self, name=None, city=None, status=None, overrides=None):
        """Generates a bubble-tea shop with menu, seating, staff, branches, equipment and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``shop_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``base_flavors``, ``toppings``, ``sizes``, ``sugar_levels``, ``ice_levels``, ``seats_count``, ``staff_count``, ``branches_count``, ``delivery_available``, ``drive_thru``, ``mobile_ordering``, ``loyalty_program``, ``custom_cup_printing``, ``seasonal_drinks``, ``boba_cooking_hours``, ``base_price``, ``large_size_extra``, ``topping_price``, ``avg_order_value``, ``daily_cups_sold``, ``packaging``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bubble Tea Shop |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SHOP_NAMES)} {city}"
        record = {
            "shop_id": f"bts_{secrets.token_hex(4)}",
            "shop_code": f"BTS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "shop_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'University Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@bobatea.example.sa",
            "website": f"https://www.boba_{secrets.token_hex(2)}.example.sa",
            "base_flavors": random.sample(self.BASE_FLAVORS, k=random.randint(5, 10)),
            "toppings": random.sample(self.TOPPINGS, k=random.randint(4, 8)),
            "sizes": list(self.SIZES.keys()),
            "sugar_levels": list(self.SUGAR_LEVELS),
            "ice_levels": list(self.ICE_LEVELS),
            "seats_count": random.randint(0, 60),
            "staff_count": random.randint(3, 30),
            "branches_count": random.randint(1, 12),
            "delivery_available": random.choice([True, True, False]),
            "drive_thru": random.choice([False, False, True]),
            "mobile_ordering": random.choice([True, True, False]),
            "loyalty_program": True,
            "custom_cup_printing": random.choice([True, True, False]),
            "seasonal_drinks": random.choice([True, True, False]),
            "boba_cooking_hours": random.choice([2, 3, 4, 6]),
            "base_price": round(random.uniform(10, 22), 2),
            "large_size_extra": round(random.uniform(2, 5), 2),
            "topping_price": round(random.uniform(2, 6), 2),
            "avg_order_value": round(random.uniform(18, 45), 2),
            "daily_cups_sold": random.randint(50, 900),
            "packaging": random.choice(["Plastic cup", "Paper cup", "Reusable cup", "Eco cup"]),
            "opening_hours": random.choice(["10:00-00:00", "11:00-01:00", "09:00-23:00", "12:00-02:00"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2500),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "closed", "maintenance", "new"]),
            "notes": random.choice(["", "Fresh boba every 3 hours", "Student discount", "Custom sugar levels", "Delivery available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bubble Tea Branch")
    def generate_bubble_tea_branch(self, shop=None, name=None, city=None, status=None, overrides=None):
        """Generates a shop branch with address, seating, staff, daily cups and opening hours.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``branch_id``, ``branch_code``, ``shop_id``, ``shop_name``, ``name``, ``city``, ``district``, ``address``, ``phone``, ``seats_count``, ``staff_count``, ``manager_name``, ``size_sqm``, ``kitchen_capacity_cups_hour``, ``daily_cups_sold``, ``delivery_available``, ``drive_thru``, ``seating_area``, ``wifi``, ``open_date``, ``opening_hours``, ``shop``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bubble Tea Branch |
        """
        shop = shop or self.generate_bubble_tea_shop()
        city = city or random.choice(self.CITIES)
        name = name or f"{shop.get('name', 'Boba')} {city} Branch"
        record = {
            "branch_id": f"btsb_{secrets.token_hex(4)}",
            "branch_code": f"BR-{random.randint(10, 99)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "name": name,
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Corniche Road', 'Main Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "seats_count": random.randint(0, 80),
            "staff_count": random.randint(2, 25),
            "manager_name": self._person(),
            "size_sqm": round(random.uniform(25, 200), 1),
            "kitchen_capacity_cups_hour": random.randint(40, 300),
            "daily_cups_sold": random.randint(50, 900),
            "delivery_available": random.choice([True, True, False]),
            "drive_thru": random.choice([False, False, True]),
            "seating_area": random.choice([True, True, False]),
            "wifi": random.choice([True, True, False]),
            "open_date": self._date_from_days(-random.randint(30, 1200)).isoformat(),
            "opening_hours": random.choice(["10:00-00:00", "11:00-01:00", "09:00-23:00", "12:00-02:00"]),
            "shop": shop,
            "status": status or random.choice(["open", "open", "open", "busy", "closed", "renovation", "planned"]),
            "notes": random.choice(["", "Mall kiosk", "Drive-thru lane", "Study-friendly seating", "Flagship branch"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bubble Tea Topping")
    def generate_bubble_tea_topping(self, shop=None, name=None, category=None, status=None, overrides=None):
        """Generates a topping with category, portion size, cost, price, calories and stock.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``topping_id``, ``topping_code``, ``shop_id``, ``shop_name``, ``name``, ``category``, ``portion_grams``, ``cost_per_portion``, ``price_per_portion``, ``gross_margin``, ``calories``, ``sugar_grams``, ``vegan``, ``gluten_free``, ``prep_minutes``, ``shelf_life_hours``, ``stock_quantity``, ``popular``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bubble Tea Topping |
        """
        shop = shop or self.generate_bubble_tea_shop()
        name = name or random.choice(self.TOPPINGS)
        portion = round(random.uniform(30, 90), 1)
        cost = round(random.uniform(0.4, 2.2), 2)
        price = round(float(shop.get("topping_price", 4.0)), 2)
        record = {
            "topping_id": f"btt_{secrets.token_hex(4)}",
            "topping_code": f"TOP-{random.randint(100, 999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "name": name,
            "category": category or random.choice(["Boba", "Jelly", "Pudding", "Foam", "Fruit", "Crunch"]),
            "portion_grams": portion,
            "cost_per_portion": cost,
            "price_per_portion": price,
            "gross_margin": round(price - cost, 2),
            "calories": random.randint(30, 180),
            "sugar_grams": round(random.uniform(3, 22), 1),
            "vegan": random.choice([True, False]),
            "gluten_free": random.choice([True, False]),
            "prep_minutes": random.choice([0, 0, 5, 10, 15, 30]),
            "shelf_life_hours": random.choice([4, 6, 8, 12, 24, 72]),
            "stock_quantity": random.randint(0, 500),
            "popular": random.choice([True, True, False]),
            "shop": shop,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "low_stock", "sold_out", "seasonal"]),
            "notes": random.choice(["", "Chewy texture", "Prepared in-house", "Imported", "Customer favorite"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bubble Tea Menu Item")
    def generate_bubble_tea_menu_item(self, shop=None, name=None, base_flavor=None, size=None, price=None, status=None, overrides=None):
        """Generates a menu item with base flavor, size, pricing, cost, margin, sugar and topping options.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``base_flavor`` (default ``None``): Optional base flavor value; the default or a generated value is used when omitted.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``item_id``, ``item_code``, ``shop_id``, ``shop_name``, ``name``, ``base_flavor``, ``category``, ``size``, ``price``, ``cost``, ``gross_margin``, ``gross_margin_percent``, ``calories``, ``sugar_grams``, ``caffeine_mg``, ``default_sugar``, ``default_ice``, ``milk_type``, ``included_toppings``, ``optional_toppings``, ``topping_price``, ``popular``, ``cups_sold_today``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bubble Tea Menu Item |
        """
        shop = shop or self.generate_bubble_tea_shop()
        base_flavor = base_flavor or random.choice(shop.get("base_flavors", self.BASE_FLAVORS))
        size = size if size in self.SIZES else random.choice(list(self.SIZES.keys()))
        name = name or f"{base_flavor} ({size})"
        base = float(shop.get("base_price", 15.0))
        default_price = round(base * self.SIZES[size] + (float(shop.get("large_size_extra", 3.0)) if size in ("Large", "Extra Large") else 0.0), 2)
        unit_price = round(float(price) if price is not None else default_price, 2)
        cost = round(unit_price * random.uniform(0.25, 0.45), 2)
        record = {
            "item_id": f"bti_{secrets.token_hex(4)}",
            "item_code": f"BTI-{random.randint(1000, 9999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "name": name,
            "base_flavor": base_flavor,
            "category": random.choice(["Milk Tea", "Fruit Tea", "Smoothie", "Specialty", "Seasonal", "Coffee", "Hot Drink"]),
            "size": size,
            "price": unit_price,
            "cost": cost,
            "gross_margin": round(unit_price - cost, 2),
            "gross_margin_percent": round((unit_price - cost) / max(0.01, unit_price) * 100.0, 1),
            "calories": random.randint(120, 650),
            "sugar_grams": round(random.uniform(8, 55), 1),
            "caffeine_mg": random.choice([0, 40, 70, 100, 130, 160]),
            "default_sugar": random.choice(self.SUGAR_LEVELS),
            "default_ice": random.choice(self.ICE_LEVELS),
            "milk_type": random.choice(["Fresh milk", "Lactose-free", "Oat milk", "Coconut milk", "Non-dairy creamer", "No milk"]),
            "included_toppings": random.sample(shop.get("toppings", self.TOPPINGS), k=min(len(shop.get("toppings", self.TOPPINGS)), random.randint(0, 2))),
            "optional_toppings": random.sample(shop.get("toppings", self.TOPPINGS), k=min(len(shop.get("toppings", self.TOPPINGS)), random.randint(3, 6))),
            "topping_price": float(shop.get("topping_price", 4.0)),
            "popular": random.choice([True, True, False]),
            "cups_sold_today": random.randint(0, 180),
            "shop": shop,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "limited", "sold_out", "seasonal", "inactive"]),
            "notes": random.choice(["", "Best seller", "New flavor", "Vegan option", "Strong tea base"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bubble Tea Recipe")
    def generate_bubble_tea_recipe(self, shop=None, menu_item=None, status=None, overrides=None):
        """Generates a drink recipe with tea, water, milk, syrup, ice, toppings, steps and batch cost.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``menu_item`` (default ``None``): Optional existing menu-item record to link or reuse.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``recipe_id``, ``recipe_code``, ``shop_id``, ``menu_item_id``, ``menu_item_name``, ``base_flavor``, ``size``, ``tea_grams``, ``water_ml``, ``brewing_temperature_c``, ``steep_minutes``, ``milk_ml``, ``sweetener_ml``, ``ice_grams``, ``toppings``, ``sugar_level``, ``ice_level``, ``steps``, ``prep_minutes``, ``batch_cost``, ``standard_cost``, ``verified``, ``shop``, ``menu_item``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bubble Tea Recipe |
        """
        shop = shop or self.generate_bubble_tea_shop()
        menu_item = menu_item or self.generate_bubble_tea_menu_item(shop=shop)
        size = menu_item.get("size", "Medium")
        scale = {"Small": 0.85, "Medium": 1.0, "Large": 1.2, "Extra Large": 1.4}.get(size, 1.0)
        tea_grams = round(random.uniform(5, 12) * scale, 1)
        water_ml = int(round(random.uniform(180, 260) * scale))
        milk_ml = int(round(random.uniform(60, 160) * scale))
        syrup_ml = int(round(random.uniform(15, 45) * scale))
        ice_grams = int(round(random.uniform(80, 180) * scale))
        topping_list = list(menu_item.get("included_toppings", []))
        batch_cost = round(random.uniform(2.5, 9.5) * scale, 2)
        record = {
            "recipe_id": f"btr_{secrets.token_hex(4)}",
            "recipe_code": f"REC-{random.randint(1000, 9999)}",
            "shop_id": shop.get("shop_id"),
            "menu_item_id": menu_item.get("item_id"),
            "menu_item_name": menu_item.get("name"),
            "base_flavor": menu_item.get("base_flavor"),
            "size": size,
            "tea_grams": tea_grams,
            "water_ml": water_ml,
            "brewing_temperature_c": random.choice([80, 85, 90, 95, 100]),
            "steep_minutes": random.choice([2, 3, 4, 5, 7]),
            "milk_ml": milk_ml,
            "sweetener_ml": syrup_ml,
            "ice_grams": ice_grams,
            "toppings": topping_list or [random.choice(shop.get("toppings", self.TOPPINGS))],
            "sugar_level": random.choice(self.SUGAR_LEVELS),
            "ice_level": random.choice(self.ICE_LEVELS),
            "steps": random.sample(["Brew tea", "Shake with milk", "Add sweetener", "Add ice", "Add toppings", "Seal cup", "Rinse shaker", "Serve chilled"], k=random.randint(4, 7)),
            "prep_minutes": random.randint(2, 12),
            "batch_cost": batch_cost,
            "standard_cost": round(batch_cost * random.uniform(0.9, 1.1), 2),
            "verified": random.choice([True, True, False]),
            "shop": shop,
            "menu_item": menu_item,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "draft", "testing", "seasonal", "archived"]),
            "notes": random.choice(["", "Barista favorite", "Balanced sweetness", "Fresh tea every batch", "Standardized recipe"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bubble Tea Customer")
    def generate_bubble_tea_customer(self, shop=None, name=None, status=None, overrides=None):
        """Generates a customer profile with favorite flavor, preferences, visits and loyalty points.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``shop_id``, ``shop_name``, ``name``, ``phone``, ``email``, ``favorite_flavor``, ``favorite_topping``, ``preferred_size``, ``sugar_preference``, ``ice_preference``, ``milk_preference``, ``visits_count``, ``orders_count``, ``loyalty_points``, ``tier``, ``birthday_month``, ``favorite_branch``, ``delivery_address_saved``, ``marketing_opt_in``, ``joined_date``, ``shop``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bubble Tea Customer |
        """
        shop = shop or self.generate_bubble_tea_shop()
        name = name or self._person()
        record = {
            "customer_id": f"btc_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "favorite_flavor": random.choice(shop.get("base_flavors", self.BASE_FLAVORS)),
            "favorite_topping": random.choice(shop.get("toppings", self.TOPPINGS)),
            "preferred_size": random.choice(list(self.SIZES.keys())),
            "sugar_preference": random.choice(self.SUGAR_LEVELS),
            "ice_preference": random.choice(self.ICE_LEVELS),
            "milk_preference": random.choice(["Fresh milk", "Oat milk", "Coconut milk", "Lactose-free", "No dairy"]),
            "visits_count": random.randint(1, 160),
            "orders_count": 0,
            "loyalty_points": random.randint(0, 1200),
            "tier": random.choice(list(self.TIERS.keys())),
            "birthday_month": random.randint(1, 12),
            "favorite_branch": random.choice(["Main Branch", "Mall Branch", "University Branch", "Airport Branch", "Delivery"]),
            "delivery_address_saved": random.choice([True, True, False]),
            "marketing_opt_in": random.choice([True, False]),
            "joined_date": (self._now().date() - timedelta(days=random.randint(5, 900))).isoformat(),
            "shop": shop,
            "status": status or random.choice(["active", "active", "active", "loyal", "new", "inactive"]),
            "notes": random.choice(["", "Prefers less sugar", "Weekly regular", "Tries seasonal drinks", "Loves cheese foam"]),
        }
        record["orders_count"] = record["visits_count"]
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bubble Tea Order")
    def generate_bubble_tea_order(self, shop=None, item=None, quantity=None, order_date=None, status=None, overrides=None):
        """Generates a drink order with size, sugar, ice, toppings, pricing, discount, VAT and total.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``item`` (default ``None``): Optional existing item record to link or reuse.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``item_id``, ``item_name``, ``base_flavor``, ``quantity``, ``size``, ``sugar_level``, ``ice_level``, ``toppings``, ``unit_price``, ``toppings_total``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``customer_name``, ``order_date``, ``order_time``, ``channel``, ``payment_method``, ``cup_size_upgrade``, ``straw_requested``, ``shop``, ``item``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bubble Tea Order |
        """
        shop = shop or self.generate_bubble_tea_shop()
        item = item or self.generate_bubble_tea_menu_item(shop=shop)
        qty = int(quantity) if quantity is not None else random.randint(1, 4)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        unit_price = float(item.get("price", 18.0))
        toppings = random.sample(shop.get("toppings", self.TOPPINGS), k=min(len(shop.get("toppings", self.TOPPINGS)), random.randint(0, 2)))
        topping_price = float(shop.get("topping_price", 4.0))
        toppings_total = round(topping_price * len(toppings) * qty, 2)
        subtotal = round(unit_price * qty + toppings_total, 2)
        discount_pct = 10 if qty >= 3 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "order_id": f"bto_{secrets.token_hex(4)}",
            "order_number": f"BTO-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "item_id": item.get("item_id"),
            "item_name": item.get("name"),
            "base_flavor": item.get("base_flavor"),
            "quantity": qty,
            "size": item.get("size"),
            "sugar_level": random.choice(self.SUGAR_LEVELS),
            "ice_level": random.choice(self.ICE_LEVELS),
            "toppings": toppings,
            "unit_price": unit_price,
            "toppings_total": toppings_total,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "customer_name": self._person(),
            "order_date": day.isoformat(),
            "order_time": f"{random.randint(10, 23):02d}:{random.choice(['00', '10', '20', '30', '40', '50'])}",
            "channel": random.choice(["In-store", "Mobile App", "Delivery Platform", "Drive-thru", "Kiosk"]),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Wallet"]),
            "cup_size_upgrade": random.choice([False, False, True]),
            "straw_requested": random.choice([True, True, False]),
            "shop": shop,
            "item": item,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["pending", "preparing", "ready", "completed", "completed", "cancelled", "refunded"]),
            "notes": random.choice(["", "Less ice", "Extra pearls", "No straw", "Birthday drink"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bubble Tea Membership")
    def generate_bubble_tea_membership(self, shop=None, customer=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a loyalty membership with tier, fee, points, benefits, validity and status.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``customer`` (default ``None``): Optional existing customer record to link or reuse.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``shop_id``, ``customer_id``, ``customer_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``subtotal``, ``vat_amount``, ``total``, ``welcome_points``, ``discount_percent``, ``free_drink_every``, ``birthday_drink``, ``priority_ordering``, ``points_balance``, ``customer``, ``shop``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bubble Tea Membership |
        """
        shop = shop or self.generate_bubble_tea_shop()
        customer = customer or self.generate_bubble_tea_customer(shop=shop)
        tier = tier if tier in self.TIERS else random.choice(list(self.TIERS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        annual = self.TIERS[tier]
        subtotal = round(annual * duration / 12.0, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "membership_id": f"btmm_{secrets.token_hex(4)}",
            "membership_number": f"BTM-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "tier": tier,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "welcome_points": {"Green": 20, "Silver": 100, "Gold": 250, "VIP": 600}.get(tier, 20),
            "discount_percent": {"Green": 0, "Silver": 5, "Gold": 10, "VIP": 15}.get(tier, 0),
            "free_drink_every": {"Green": 10, "Silver": 8, "Gold": 6, "VIP": 4}.get(tier, 10),
            "birthday_drink": tier in ("Gold", "VIP"),
            "priority_ordering": tier == "VIP",
            "points_balance": random.randint(0, 900),
            "customer": customer,
            "shop": shop,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Loyalty points active", "Free drink unlocked", "Birthday gift included", "VIP priority lane"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bubble Tea Catering Order")
    def generate_bubble_tea_catering_order(self, shop=None, item=None, cups=None, event_date=None, status=None, overrides=None):
        """Generates a catering order with cups, delivery fee, discount, VAT, total and deposit.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``item`` (default ``None``): Optional existing item record to link or reuse.
        - ``cups`` (default ``None``): Optional cups value; the default or a generated value is used when omitted.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``catering_id``, ``catering_code``, ``shop_id``, ``item_id``, ``item_name``, ``cups``, ``event_name``, ``event_date``, ``delivery_time``, ``delivery_address``, ``unit_price``, ``subtotal``, ``delivery_fee``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``deposit_amount``, ``balance_due``, ``paper_cups``, ``custom_labels``, ``setup_staff``, ``shop``, ``item``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bubble Tea Catering Order |
        """
        shop = shop or self.generate_bubble_tea_shop()
        item = item or self.generate_bubble_tea_menu_item(shop=shop)
        count = int(cups) if cups is not None else random.randint(20, 200)
        day = date.fromisoformat(str(event_date)) if event_date else self._date_from_days(None)
        unit_price = float(item.get("price", 18.0))
        subtotal = round(unit_price * count, 2)
        delivery = round(random.uniform(0, 300), 2)
        discount_pct = 15 if count >= 50 else 10
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount + delivery) * 0.15, 2)
        total = round(subtotal - discount + delivery + vat, 2)
        record = {
            "catering_id": f"btcat_{secrets.token_hex(4)}",
            "catering_code": f"CAT-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "item_id": item.get("item_id"),
            "item_name": item.get("name"),
            "cups": count,
            "event_name": random.choice(["Corporate Meeting", "Birthday Party", "Wedding", "School Event", "University Fair", "Product Launch", "Family Gathering"]),
            "event_date": day.isoformat(),
            "delivery_time": random.choice(["09:00", "11:00", "13:00", "15:00", "17:00", "19:00"]),
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'University Road'])}, {shop.get('city')}",
            "unit_price": unit_price,
            "subtotal": subtotal,
            "delivery_fee": delivery,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": total,
            "deposit_amount": round(total * 0.3, 2),
            "balance_due": round(total - round(total * 0.3, 2), 2),
            "paper_cups": random.choice([True, True, False]),
            "custom_labels": random.choice([True, False]),
            "setup_staff": random.choice([True, False]),
            "shop": shop,
            "item": item,
            "currency": shop.get("currency", "SAR"),
            "status": status or random.choice(["inquiry", "confirmed", "confirmed", "preparing", "delivered", "cancelled"]),
            "notes": random.choice(["", "Mixed flavors requested", "Delivery to office lobby", "Deposit paid", "Extra straws included"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Bubble Tea Shop Invoice")
    def generate_bubble_tea_shop_invoice(self, shop=None, order=None, catering=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled bubble-tea invoice from orders, catering and memberships.

        Arguments:
        - ``shop`` (default ``None``): Optional existing shop record to link or reuse.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``catering`` (default ``None``): Optional catering value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``shop_id``, ``shop_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``shop``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bubble Tea Shop Invoice |
        """
        shop = shop or self.generate_bubble_tea_shop()
        items = []
        if order:
            items.append({"description": f"{order.get('item_name', 'Drink')} x {order.get('quantity', 1)}", "quantity": 1, "unit_price": float(order.get("subtotal", 0.0))})
        if catering:
            items.append({"description": f"Catering {catering.get('event_name', '')} ({catering.get('cups', 0)} cups)", "quantity": 1, "unit_price": float(catering.get("subtotal", 0.0))})
            if float(catering.get("delivery_fee", 0.0) or 0.0) > 0:
                items.append({"description": "Catering delivery", "quantity": 1, "unit_price": float(catering.get("delivery_fee", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Bubble tea order", "quantity": 1, "unit_price": float(shop.get("base_price", 15.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"bti_{secrets.token_hex(4)}",
            "invoice_number": f"INV-BTS-{random.randint(100000, 999999)}",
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
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "shop": shop,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Catering invoice", "Membership included", "Event order"]),
        }
        return self._merge_overrides(record, overrides)
