import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class JuiceBarDataGenerator:
    """
    Robot Framework library for juice-bar test data: shops, recipes, menu items,
    suppliers, customers, orders, cleanse packs, subscriptions, catering orders
    and invoices.

    Generators are dynamic, derive recipe costs, size pricing, bottle counts and
    order totals from linked records and accept optional explicit arguments plus
    an ``overrides`` dictionary.

    Examples:
    | ${bar}= | Generate Juice Bar | city=Riyadh |
    | ${recipe}= | Generate Juice Recipe | size=Large |
    | ${order}= | Generate Juice Bar Order | quantity=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BASE_INGREDIENTS = ["Orange", "Mango", "Pineapple", "Apple", "Watermelon", "Pomegranate", "Lemon", "Strawberry", "Banana", "Kiwi", "Carrot", "Beetroot", "Spinach", "Cucumber", "Grapefruit"]
    BOOSTERS = ["Ginger", "Mint", "Chia Seeds", "Protein Powder", "Spirulina", "Honey", "Oats", "Turmeric", "Cinnamon", "Matcha", "Collagen", "Flaxseed"]
    SIZES = {"Small": 0.8, "Regular": 1.0, "Large": 1.25, "Bottle 500ml": 1.1, "Bottle 1L": 1.9}
    CATEGORIES = ["Cold Pressed", "Smoothie", "Detox", "Protein Shake", "Fruit Juice", "Shot", "Cleanse", "Kids"]
    MEMBERSHIP_TIERS = {"Sip": 0.0, "Fresh": 39.0, "Vital": 89.0, "Detox": 169.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Corniche"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    BAR_NAMES = ["Juice Lab", "Fresh Press", "Green Sip", "Vital Juice", "Pure Blend", "Squeeze Bar", "Detox Corner", "Sunny Pulp"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(JuiceBarDataGenerator.FIRST_NAMES)} {random.choice(JuiceBarDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Juice Bar Base Ingredients")
    def get_juice_bar_base_ingredients(self):
        """Returns supported juice base ingredients.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Juice Bar Base Ingredients |
        """
        return list(self.BASE_INGREDIENTS)

    @keyword("Get Juice Bar Boosters")
    def get_juice_bar_boosters(self):
        """Returns supported juice boosters.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Juice Bar Boosters |
        """
        return list(self.BOOSTERS)

    @keyword("Generate Juice Bar")
    def generate_juice_bar(self, name=None, city=None, status=None, overrides=None):
        """Generates a juice bar with bases, boosters, equipment, branches, services and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``bar_id``, ``bar_code``, ``name``, ``owner_name``, ``bar_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``base_ingredients``, ``boosters``, ``categories``, ``seats_count``, ``staff_count``, ``branches_count``, ``cold_press_machine``, ``centrifugal_juicer``, ``blenders_count``, ``bottling_line``, ``delivery_available``, ``mobile_ordering``, ``subscription_service``, ``cleanse_programs``, ``loyalty_program``, ``seating_area``, ``sugar_free_options``, ``organic_ingredients``, ``base_price``, ``booster_price``, ``bottle_price``, ``avg_order_value``, ``daily_cups_sold``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Juice Bar |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.BAR_NAMES)} {city}"
        record = {
            "bar_id": f"jbc_{secrets.token_hex(4)}",
            "bar_code": f"JBC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "bar_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@juicebar.example.sa",
            "website": f"https://www.juice_{secrets.token_hex(2)}.example.sa",
            "base_ingredients": random.sample(self.BASE_INGREDIENTS, k=random.randint(8, 14)),
            "boosters": random.sample(self.BOOSTERS, k=random.randint(5, 10)),
            "categories": random.sample(self.CATEGORIES, k=random.randint(4, 7)),
            "seats_count": random.randint(0, 40),
            "staff_count": random.randint(3, 25),
            "branches_count": random.randint(1, 8),
            "cold_press_machine": random.choice([True, True, False]),
            "centrifugal_juicer": random.choice([True, True, False]),
            "blenders_count": random.randint(2, 12),
            "bottling_line": random.choice([True, True, False]),
            "delivery_available": random.choice([True, True, False]),
            "mobile_ordering": random.choice([True, True, False]),
            "subscription_service": random.choice([True, True, False]),
            "cleanse_programs": random.choice([True, True, False]),
            "loyalty_program": True,
            "seating_area": random.choice([True, True, False]),
            "sugar_free_options": random.choice([True, True, False]),
            "organic_ingredients": random.choice([True, True, False]),
            "base_price": round(random.uniform(10, 24), 2),
            "booster_price": round(random.uniform(3, 8), 2),
            "bottle_price": round(random.uniform(16, 35), 2),
            "avg_order_value": round(random.uniform(20, 60), 2),
            "daily_cups_sold": random.randint(50, 700),
            "opening_hours": random.choice(["07:00-23:00", "08:00-00:00", "06:30-22:00", "09:00-23:00"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2000),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "closed", "maintenance", "new"]),
            "notes": random.choice(["", "Cold-pressed daily", "Organic produce", "Cleanse programs", "No added sugar"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Juice Recipe")
    def generate_juice_recipe(self, bar=None, name=None, size=None, price=None, status=None, overrides=None):
        """Generates a juice recipe with ingredients, boosters, size, cost, price, margin, calories and diet flags.

        Arguments:
        - ``bar`` (default ``None``): Optional existing juice bar record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``recipe_id``, ``recipe_code``, ``bar_id``, ``bar_name``, ``name``, ``category``, ``size``, ``base_ingredients``, ``boosters``, ``ingredients_grams``, ``calories``, ``sugar_grams``, ``protein_grams``, ``fiber_grams``, ``prep_minutes``, ``cold_pressed``, ``vegan``, ``gluten_free``, ``dairy_free``, ``sugar_free``, ``cost_per_serving``, ``price``, ``gross_margin``, ``gross_margin_percent``, ``shelf_life_hours``, ``bar``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Juice Recipe |
        """
        bar = bar or self.generate_juice_bar()
        size = size if size in self.SIZES else random.choice(list(self.SIZES.keys()))
        bases = random.sample(bar.get("base_ingredients", self.BASE_INGREDIENTS), k=min(len(bar.get("base_ingredients", self.BASE_INGREDIENTS)), random.randint(2, 4)))
        name = name or f"{bases[0]} {' & '.join(bases[1:2])} {random.choice(['Blend', 'Boost', 'Glow', 'Detox', 'Zing', 'Fresh'])}"
        scale = self.SIZES[size]
        default_price = round(float(bar.get("base_price", 15.0)) * scale + random.uniform(2, 8) * scale, 2)
        unit_price = round(float(price) if price is not None else default_price, 2)
        cost = round(unit_price * random.uniform(0.28, 0.48), 2)
        boosters = random.sample(bar.get("boosters", self.BOOSTERS), k=min(len(bar.get("boosters", self.BOOSTERS)), random.randint(0, 3)))
        record = {
            "recipe_id": f"jbr_{secrets.token_hex(4)}",
            "recipe_code": f"REC-{random.randint(1000, 9999)}",
            "bar_id": bar.get("bar_id"),
            "bar_name": bar.get("name"),
            "name": name,
            "category": random.choice(bar.get("categories", self.CATEGORIES)),
            "size": size,
            "base_ingredients": bases,
            "boosters": boosters,
            "ingredients_grams": random.randint(150, 500),
            "calories": random.randint(80, 420),
            "sugar_grams": round(random.uniform(8, 42), 1),
            "protein_grams": round(random.uniform(1, 22), 1),
            "fiber_grams": round(random.uniform(2, 12), 1),
            "prep_minutes": random.randint(2, 10),
            "cold_pressed": random.choice([True, False]),
            "vegan": random.choice([True, True, False]),
            "gluten_free": random.choice([True, True, False]),
            "dairy_free": random.choice([True, True, False]),
            "sugar_free": random.choice([False, False, True]),
            "cost_per_serving": cost,
            "price": unit_price,
            "gross_margin": round(unit_price - cost, 2),
            "gross_margin_percent": round((unit_price - cost) / max(0.01, unit_price) * 100.0, 1),
            "shelf_life_hours": random.choice([4, 8, 12, 24, 48, 72]) if random.choice([True, False]) else 0,
            "bar": bar,
            "currency": bar.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "seasonal", "limited", "inactive"]),
            "notes": random.choice(["", "Customer favorite", "Detox blend", "High protein", "No added sugar"]),
        }
        if record["cold_pressed"]:
            record["shelf_life_hours"] = random.choice([24, 48, 72])
        else:
            record["shelf_life_hours"] = random.choice([4, 8, 12, 24])
        return self._merge_overrides(record, overrides)

    @keyword("Generate Juice Menu Item")
    def generate_juice_menu_item(self, bar=None, recipe=None, size=None, price=None, status=None, overrides=None):
        """Generates a printed menu item with linked recipe, category, size, price, cost, margin and stock.

        Arguments:
        - ``bar`` (default ``None``): Optional existing juice bar record to link or reuse.
        - ``recipe`` (default ``None``): Optional existing recipe record to link or reuse.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``item_id``, ``item_code``, ``bar_id``, ``recipe_id``, ``recipe_name``, ``name``, ``category``, ``size``, ``price``, ``cost``, ``gross_margin``, ``gross_margin_percent``, ``calories``, ``sugar_grams``, ``prepared_volume_ml``, ``boosters_available``, ``booster_price``, ``popular``, ``units_sold_today``, ``stock_prepared_ml``, ``bar``, ``recipe``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Juice Menu Item |
        """
        bar = bar or self.generate_juice_bar()
        recipe = recipe or self.generate_juice_recipe(bar=bar, size=size or "Regular")
        size = size if size in self.SIZES else recipe.get("size", "Regular")
        scale = self.SIZES[size] / max(0.1, self.SIZES.get(recipe.get("size", "Regular"), 1.0))
        default_price = round(float(recipe.get("price", 15.0)) * scale, 2)
        unit_price = round(float(price) if price is not None else default_price, 2)
        cost = round(float(recipe.get("cost_per_serving", 5.0)) * scale, 2)
        record = {
            "item_id": f"jbi_{secrets.token_hex(4)}",
            "item_code": f"JBI-{random.randint(1000, 9999)}",
            "bar_id": bar.get("bar_id"),
            "recipe_id": recipe.get("recipe_id"),
            "recipe_name": recipe.get("name"),
            "name": f"{recipe.get('name', 'Fresh Juice')} ({size})",
            "category": recipe.get("category"),
            "size": size,
            "price": unit_price,
            "cost": cost,
            "gross_margin": round(unit_price - cost, 2),
            "gross_margin_percent": round((unit_price - cost) / max(0.01, unit_price) * 100.0, 1),
            "calories": int(round(float(recipe.get("calories", 180)) * scale)),
            "sugar_grams": round(float(recipe.get("sugar_grams", 20)) * scale, 1),
            "prepared_volume_ml": {"Small": 250, "Regular": 350, "Large": 500, "Bottle 500ml": 500, "Bottle 1L": 1000}.get(size, 350),
            "boosters_available": random.sample(bar.get("boosters", self.BOOSTERS), k=min(len(bar.get("boosters", self.BOOSTERS)), random.randint(3, 6))),
            "booster_price": float(bar.get("booster_price", 5.0)),
            "popular": random.choice([True, True, False]),
            "units_sold_today": random.randint(0, 180),
            "stock_prepared_ml": random.randint(0, 4000),
            "bar": bar,
            "recipe": recipe,
            "currency": bar.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "limited", "sold_out", "seasonal", "inactive"]),
            "notes": random.choice(["", "Best seller", "New recipe", "Detox pick", "Kids favorite"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Juice Bar Supplier")
    def generate_juice_bar_supplier(self, bar=None, name=None, category=None, status=None, overrides=None):
        """Generates a supplier with category, products, lead days, minimum order, cold chain and rating.

        Arguments:
        - ``bar`` (default ``None``): Optional existing juice bar record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``supplier_id``, ``supplier_code``, ``bar_id``, ``name``, ``category``, ``contact_name``, ``phone``, ``email``, ``city``, ``products``, ``lead_time_days``, ``minimum_order_sar``, ``delivery_days``, ``cold_chain``, ``organic_certified``, ``credit_terms``, ``rating``, ``bar``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Juice Bar Supplier |
        """
        bar = bar or self.generate_juice_bar()
        name = name or random.choice(["Fresh Farms", "Gulf Produce", "Green Valley", "Al Noor Fruits", "Pure Harvest", "Cold Supply", "Organic Hub"])
        category = category or random.choice(["Fresh Fruit", "Vegetables", "Dairy Alternatives", "Boosters", "Bottles & Packaging", "Cleaning Supplies"])
        record = {
            "supplier_id": f"jbsup_{secrets.token_hex(4)}",
            "supplier_code": f"SUP-{random.randint(1000, 9999)}",
            "bar_id": bar.get("bar_id"),
            "name": name,
            "category": category,
            "contact_name": self._person(),
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"sales_{secrets.token_hex(3)}@supplier.example.sa",
            "city": random.choice(self.CITIES),
            "products": random.sample(["Oranges", "Mangoes", "Pineapples", "Strawberries", "Ginger", "Mint", "Protein powder", "Glass bottles", "Paper cups", "Seeds"], k=random.randint(2, 5)),
            "lead_time_days": random.randint(1, 7),
            "minimum_order_sar": round(random.uniform(100, 1800), 2),
            "delivery_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Sat"], k=random.randint(1, 4)),
            "cold_chain": category in ("Fresh Fruit", "Vegetables") or random.choice([False, True]),
            "organic_certified": random.choice([True, False]),
            "credit_terms": random.choice(["Cash", "Net 15", "Net 30", "Weekly"]),
            "rating": round(random.uniform(3.8, 5.0), 1),
            "bar": bar,
            "status": status or random.choice(["active", "active", "active", "new", "on_hold", "inactive"]),
            "notes": random.choice(["", "Local supplier", "Organic produce", "Fast delivery", "Reliable quality"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Juice Bar Customer")
    def generate_juice_bar_customer(self, bar=None, name=None, status=None, overrides=None):
        """Generates a customer with favorite juice, health goal, preferences, visits and loyalty points.

        Arguments:
        - ``bar`` (default ``None``): Optional existing juice bar record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``bar_id``, ``bar_name``, ``name``, ``phone``, ``email``, ``favorite_flavor``, ``favorite_booster``, ``preferred_size``, ``health_goal``, ``dietary_preference``, ``visits_count``, ``orders_count``, ``loyalty_points``, ``tier``, ``birthday_month``, ``subscription_active``, ``delivery_address_saved``, ``marketing_opt_in``, ``joined_date``, ``bar``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Juice Bar Customer |
        """
        bar = bar or self.generate_juice_bar()
        name = name or self._person()
        record = {
            "customer_id": f"jbcust_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "bar_id": bar.get("bar_id"),
            "bar_name": bar.get("name"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "favorite_flavor": random.choice(bar.get("base_ingredients", self.BASE_INGREDIENTS)),
            "favorite_booster": random.choice(bar.get("boosters", self.BOOSTERS)),
            "preferred_size": random.choice(list(self.SIZES.keys())),
            "health_goal": random.choice(["Detox", "Weight loss", "Energy boost", "Immunity", "Muscle recovery", "General wellness"]),
            "dietary_preference": random.choice(["No preference", "Vegan", "Sugar-free", "Dairy-free", "Gluten-free"]),
            "visits_count": random.randint(1, 160),
            "orders_count": 0,
            "loyalty_points": random.randint(0, 900),
            "tier": random.choice(list(self.MEMBERSHIP_TIERS.keys())),
            "birthday_month": random.randint(1, 12),
            "subscription_active": random.choice([True, False]),
            "delivery_address_saved": random.choice([True, True, False]),
            "marketing_opt_in": random.choice([True, False]),
            "joined_date": (self._now().date() - timedelta(days=random.randint(5, 900))).isoformat(),
            "bar": bar,
            "status": status or random.choice(["active", "active", "active", "loyal", "new", "inactive"]),
            "notes": random.choice(["", "Morning regular", "Cleanse subscriber", "Loves ginger", "Prefers no sugar"]),
        }
        record["orders_count"] = record["visits_count"]
        return self._merge_overrides(record, overrides)

    @keyword("Generate Juice Bar Order")
    def generate_juice_bar_order(self, bar=None, item=None, quantity=None, order_date=None, status=None, overrides=None):
        """Generates a juice order with size, boosters, pricing, discount, VAT and total.

        Arguments:
        - ``bar`` (default ``None``): Optional existing juice bar record to link or reuse.
        - ``item`` (default ``None``): Optional existing menu-item record to link or reuse.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``bar_id``, ``item_id``, ``item_name``, ``recipe_name``, ``size``, ``quantity``, ``boosters``, ``unit_price``, ``boosters_total``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``customer_name``, ``order_date``, ``order_time``, ``channel``, ``payment_method``, ``sugar_level``, ``ice_level``, ``straw_requested``, ``bar``, ``item``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Juice Bar Order |
        """
        bar = bar or self.generate_juice_bar()
        item = item or self.generate_juice_menu_item(bar=bar)
        qty = int(quantity) if quantity is not None else random.randint(1, 4)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        unit_price = float(item.get("price", 18.0))
        boosters = random.sample(item.get("boosters_available", bar.get("boosters", self.BOOSTERS)), k=min(len(item.get("boosters_available", bar.get("boosters", self.BOOSTERS))), random.randint(0, 2))) if item.get("boosters_available") else []
        booster_price = float(bar.get("booster_price", 5.0))
        boosters_total = round(booster_price * len(boosters) * qty, 2)
        subtotal = round(unit_price * qty + boosters_total, 2)
        discount_pct = 10 if qty >= 3 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "order_id": f"jbo_{secrets.token_hex(4)}",
            "order_number": f"JBO-{random.randint(100000, 999999)}",
            "bar_id": bar.get("bar_id"),
            "item_id": item.get("item_id"),
            "item_name": item.get("name"),
            "recipe_name": item.get("recipe_name"),
            "size": item.get("size"),
            "quantity": qty,
            "boosters": boosters,
            "unit_price": unit_price,
            "boosters_total": boosters_total,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "customer_name": self._person(),
            "order_date": day.isoformat(),
            "order_time": f"{random.randint(7, 22):02d}:{random.choice(['00', '10', '20', '30', '40', '50'])}",
            "channel": random.choice(["In-store", "Mobile App", "Delivery Platform", "Kiosk", "Subscription"]),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Wallet"]),
            "sugar_level": random.choice(["No added sugar", "Low", "Regular"]),
            "ice_level": random.choice(["No ice", "Less ice", "Regular", "Extra ice"]),
            "straw_requested": random.choice([True, True, False]),
            "bar": bar,
            "item": item,
            "currency": bar.get("currency", "SAR"),
            "status": status or random.choice(["pending", "preparing", "ready", "completed", "completed", "cancelled", "refunded"]),
            "notes": random.choice(["", "Extra ginger", "No ice", "Detox order", "Less sweet"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Juice Cleanse Pack")
    def generate_juice_cleanse_pack(self, bar=None, recipe=None, name=None, days=None, juices_per_day=None, status=None, overrides=None):
        """Generates a cleanse pack with days, juices per day, total bottles, size, price, VAT and total.

        Arguments:
        - ``bar`` (default ``None``): Optional existing juice bar record to link or reuse.
        - ``recipe`` (default ``None``): Optional existing recipe record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``juices_per_day`` (default ``None``): Optional juices per day value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``cleanse_id``, ``cleanse_code``, ``bar_id``, ``recipe_id``, ``recipe_name``, ``name``, ``days``, ``juices_per_day``, ``total_bottles``, ``bottle_size``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``start_date``, ``delivery_included``, ``insulated_bag_included``, ``schedule_printed``, ``nutrition_guide``, ``bar``, ``recipe``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Juice Cleanse Pack |
        """
        bar = bar or self.generate_juice_bar()
        recipe = recipe or self.generate_juice_recipe(bar=bar, size="Bottle 500ml")
        name = name or random.choice(["3-Day Reset", "Weekend Detox", "Green Cleanse", "Energy Reset", "Full Body Cleanse", "Hydration Plan"])
        duration = int(days) if days is not None else random.choice([1, 2, 3, 5, 7])
        per_day = int(juices_per_day) if juices_per_day is not None else random.choice([4, 5, 6])
        bottles = duration * per_day
        unit_price = round(float(bar.get("bottle_price", 22.0)) * random.uniform(0.9, 1.15), 2)
        subtotal = round(unit_price * bottles, 2)
        discount_pct = 15 if duration >= 3 else 5
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "cleanse_id": f"jbcl_{secrets.token_hex(4)}",
            "cleanse_code": f"CLN-{random.randint(100000, 999999)}",
            "bar_id": bar.get("bar_id"),
            "recipe_id": recipe.get("recipe_id"),
            "recipe_name": recipe.get("name"),
            "name": name,
            "days": duration,
            "juices_per_day": per_day,
            "total_bottles": bottles,
            "bottle_size": random.choice(["500ml", "1L"]),
            "unit_price": unit_price,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "start_date": self._date_from_days(random.randint(1, 10)).isoformat(),
            "delivery_included": random.choice([True, True, False]),
            "insulated_bag_included": random.choice([True, False]),
            "schedule_printed": random.choice([True, True, False]),
            "nutrition_guide": random.choice([True, False]),
            "bar": bar,
            "recipe": recipe,
            "currency": bar.get("currency", "SAR"),
            "status": status or random.choice(["planned", "confirmed", "confirmed", "preparing", "delivered", "completed", "cancelled"]),
            "notes": random.choice(["", "Drink every 2 hours", "No caffeine", "Keep refrigerated", "Delivery at 8am"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Juice Bar Subscription")
    def generate_juice_bar_subscription(self, bar=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a subscription with plan, juices per week, fee, fallback discount, VAT and total.

        Arguments:
        - ``bar`` (default ``None``): Optional existing juice bar record to link or reuse.
        - ``customer`` (default ``None``): Optional existing customer record to link or reuse.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_code``, ``bar_id``, ``customer_id``, ``customer_name``, ``plan``, ``juices_per_week``, ``start_date``, ``end_date``, ``months``, ``weekly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``delivery_included``, ``pause_allowed``, ``flavor_customization``, ``skips_included``, ``auto_renew``, ``bar``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Juice Bar Subscription |
        """
        bar = bar or self.generate_juice_bar()
        customer = customer or self.generate_juice_bar_customer(bar=bar)
        plan = plan or random.choice(["2 Juices/Week", "3 Juices/Week", "5 Juices/Week", "Daily Wellness", "Family Plan"])
        duration = int(months) if months is not None else random.choice([1, 3, 6, 12])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        juices_week = {"2 Juices/Week": 2, "3 Juices/Week": 3, "5 Juices/Week": 5, "Daily Wellness": 7, "Family Plan": 10}.get(plan, 3)
        weekly_fee = round(float(bar.get("base_price", 15.0)) * juices_week * random.uniform(0.75, 0.95), 2)
        subtotal = round(weekly_fee * (duration * 4.33), 2)
        discount_pct = 15 if duration >= 6 else (5 if duration >= 3 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "subscription_id": f"jbsub_{secrets.token_hex(4)}",
            "subscription_code": f"SUB-{random.randint(100000, 999999)}",
            "bar_id": bar.get("bar_id"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "plan": plan,
            "juices_per_week": juices_week,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "weekly_fee": weekly_fee,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "delivery_included": random.choice([True, True, False]),
            "pause_allowed": random.choice([True, True, False]),
            "flavor_customization": True,
            "skips_included": random.choice([1, 2, 3]),
            "auto_renew": random.choice([True, True, False]),
            "bar": bar,
            "customer": customer,
            "currency": bar.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "paused", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Auto-renew enabled", "Pause allowed", "Custom flavors", "Delivery included"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Juice Bar Catering Order")
    def generate_juice_bar_catering_order(self, bar=None, item=None, cups=None, event_date=None, status=None, overrides=None):
        """Generates a catering order with cups, event, delivery fee, discount, VAT, total and deposit.

        Arguments:
        - ``bar`` (default ``None``): Optional existing juice bar record to link or reuse.
        - ``item`` (default ``None``): Optional existing menu-item record to link or reuse.
        - ``cups`` (default ``None``): Optional cups value; the default or a generated value is used when omitted.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``catering_id``, ``catering_code``, ``bar_id``, ``item_id``, ``item_name``, ``cups``, ``event_name``, ``event_date``, ``delivery_time``, ``delivery_address``, ``unit_price``, ``subtotal``, ``delivery_fee``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``deposit_amount``, ``balance_due``, ``bottled``, ``custom_labels``, ``setup_staff``, ``bar``, ``item``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Juice Bar Catering Order |
        """
        bar = bar or self.generate_juice_bar()
        item = item or self.generate_juice_menu_item(bar=bar)
        count = int(cups) if cups is not None else random.randint(20, 200)
        day = date.fromisoformat(str(event_date)) if event_date else self._date_from_days(None)
        unit = round(float(item.get("price", 18.0)) * 0.9, 2)
        subtotal = round(unit * count, 2)
        delivery = round(random.uniform(0, 250), 2)
        discount_pct = 15 if count >= 50 else 10
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount + delivery) * 0.15, 2)
        total = round(subtotal - discount + delivery + vat, 2)
        record = {
            "catering_id": f"jbcat_{secrets.token_hex(4)}",
            "catering_code": f"CAT-{random.randint(100000, 999999)}",
            "bar_id": bar.get("bar_id"),
            "item_id": item.get("item_id"),
            "item_name": item.get("name"),
            "cups": count,
            "event_name": random.choice(["Corporate Meeting", "Wellness Day", "Wedding", "School Event", "University Fair", "Product Launch", "Family Gathering"]),
            "event_date": day.isoformat(),
            "delivery_time": random.choice(["08:00", "10:00", "12:00", "14:00", "16:00"]),
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {bar.get('city')}",
            "unit_price": unit,
            "subtotal": subtotal,
            "delivery_fee": delivery,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": total,
            "deposit_amount": round(total * 0.3, 2),
            "balance_due": round(total - round(total * 0.3, 2), 2),
            "bottled": random.choice([True, True, False]),
            "custom_labels": random.choice([True, False]),
            "setup_staff": random.choice([True, False]),
            "bar": bar,
            "item": item,
            "currency": bar.get("currency", "SAR"),
            "status": status or random.choice(["inquiry", "confirmed", "confirmed", "preparing", "delivered", "cancelled"]),
            "notes": random.choice(["", "Mixed flavors requested", "Delivery to office lobby", "Deposit paid", "Extra cups included"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Juice Bar Invoice")
    def generate_juice_bar_invoice(self, bar=None, order=None, cleanse_pack=None, subscription=None, catering=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled juice-bar invoice from orders, cleanse packs, subscriptions and catering.

        Arguments:
        - ``bar`` (default ``None``): Optional existing juice bar record to link or reuse.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``cleanse_pack`` (default ``None``): Optional cleanse pack value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``catering`` (default ``None``): Optional catering value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``bar_id``, ``bar_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``bar``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Juice Bar Invoice |
        """
        bar = bar or self.generate_juice_bar()
        items = []
        if order:
            items.append({"description": f"{order.get('item_name', 'Juice')} x {order.get('quantity', 1)}", "quantity": 1, "unit_price": float(order.get("subtotal", 0.0))})
        if cleanse_pack:
            items.append({"description": f"{cleanse_pack.get('name', 'Cleanse pack')} ({cleanse_pack.get('days', 1)} days)", "quantity": 1, "unit_price": float(cleanse_pack.get("subtotal", 0.0))})
        if subscription:
            items.append({"description": f"{subscription.get('plan', '')} subscription ({subscription.get('months', 1)} months)", "quantity": 1, "unit_price": float(subscription.get("subtotal", 0.0))})
        if catering:
            items.append({"description": f"Catering {catering.get('event_name', '')} ({catering.get('cups', 0)} cups)", "quantity": 1, "unit_price": float(catering.get("subtotal", 0.0))})
            if float(catering.get("delivery_fee", 0.0) or 0.0) > 0:
                items.append({"description": "Catering delivery", "quantity": 1, "unit_price": float(catering.get("delivery_fee", 0.0))})
        if not items:
            items.append({"description": "Fresh juice order", "quantity": 1, "unit_price": float(bar.get("base_price", 15.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"jbi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-JBC-{random.randint(100000, 999999)}",
            "bar_id": bar.get("bar_id"),
            "bar_name": bar.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": bar.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "bar": bar,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Cleanse included", "Subscription included", "Catering order"]),
        }
        return self._merge_overrides(record, overrides)
