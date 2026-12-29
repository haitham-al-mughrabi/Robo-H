import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BakeryDataGenerator:
    """
    Robot Framework library for bakery test data: products, recipes, custom
    cake orders, daily production batches, ingredients, deliveries and reviews.

    Examples:
    | ${product}= | Generate Bakery Product | category="Cakes" |
    | ${order}= | Generate Custom Cake Order | flavor="Chocolate" |
    | ${batch}= | Generate Daily Production Batch | product=${product} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Bread", "Croissants & Pastries", "Cakes", "Cupcakes", "Cookies", "Pies & Tarts", "Donuts", "Arabic Sweets", "Cupcakes & Cake Pops", "Savory"]
    PRODUCTS = [
        ("Sourdough Loaf", "Bread", 14), ("French Baguette", "Bread", 8), ("Whole Wheat Loaf", "Bread", 12),
        ("Butter Croissant", "Croissants & Pastries", 9), ("Pain au Chocolat", "Croissants & Pastries", 11),
        ("Chocolate Cake Slice", "Cakes", 22), ("Cheesecake Slice", "Cakes", 24), ("Carrot Cake Slice", "Cakes", 20),
        ("Red Velvet Cupcake", "Cupcakes", 10), ("Chocolate Chip Cookie", "Cookies", 6), ("Date Maamoul", "Arabic Sweets", 7),
        ("Pistachio Kunafa Roll", "Arabic Sweets", 16), ("Apple Pie", "Pies & Tarts", 18), ("Glazed Donut", "Donuts", 7),
        ("Zaatar Croissant", "Savory", 10), ("Cheese Danish", "Savory", 11),
    ]
    FLAVORS = ["Chocolate", "Vanilla", "Red Velvet", "Carrot", "Lemon", "Strawberry", "Pistachio", "Date", "Coffee", "Mango"]
    FILLINGS = ["Chocolate Ganache", "Cream Cheese", "Vanilla Cream", "Fruit Jam", "Pistachio Cream", "Caramel", "Date Paste", "Lemon Curd"]
    ICINGS = ["Buttercream", "Fondant", "Ganache", "Cream Cheese Frosting", "Whipped Cream", "Glaze", "Naked Cake"]
    OCCASIONS = ["Birthday", "Wedding", "Engagement", "Graduation", "Baby Shower", "Corporate Event", "Eid", "Ramadan", "Anniversary", "Congratulations"]
    BATCH_STATUSES = ["planned", "mixing", "proofing", "baking", "cooling", "packed", "ready", "sold_out", "failed"]
    ORDER_STATUSES = ["new", "confirmed", "in_production", "decorating", "ready", "out_for_delivery", "delivered", "cancelled"]
    DELIVERY_METHODS = ["Store pickup", "Home delivery", "Courier", "Event delivery"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BakeryDataGenerator.FIRST_NAMES)} {random.choice(BakeryDataGenerator.LAST_NAMES)}"

    @keyword("Get Bakery Categories")
    def get_bakery_categories(self):
        """Returns supported bakery product categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bakery Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Cake Flavors")
    def get_cake_flavors(self):
        """Returns supported cake flavors.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cake Flavors |
        """
        return list(self.FLAVORS)

    @keyword("Generate Bakery Product")
    def generate_bakery_product(self, name=None, category=None, price=None, stock_quantity=None):
        """Generates a bakery product with price, cost, shelf life, allergens and stock.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``stock_quantity`` (default ``None``): Optional stock quantity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``name``, ``category``, ``description``, ``size``, ``weight_g``, ``price``, ``cost``, ``currency``, ``calories``, ``allergens``, ``dietary``, ``shelf_life_days``, ``storage``, ``preparation_minutes``, ``requires_preorder``, ``is_signature``, ``available``, ``stock_quantity``, ``daily_production_target``, ``created_at``.

        Example:
        | ${result}= | Generate Bakery Product |
        """
        if name:
            found = next((p for p in self.PRODUCTS if name.lower() in p[0].lower()), None)
            prod_name, prod_category, base = found or (name, category or random.choice(self.CATEGORIES), random.uniform(5, 80))
        elif category:
            pool = [p for p in self.PRODUCTS if p[1].lower() == str(category).lower()] or self.PRODUCTS
            prod_name, prod_category, base = random.choice(pool)
        else:
            prod_name, prod_category, base = random.choice(self.PRODUCTS)
        price_value = round(float(price), 2) if price is not None else round(base * random.uniform(0.95, 1.25), 2)
        stock = int(stock_quantity) if stock_quantity is not None else random.randint(0, 120)
        return {
            "product_id": f"bak_{secrets.token_hex(4)}",
            "sku": f"BK-{prod_category[:3].upper()}-{random.randint(1000, 9999)}",
            "name": prod_name,
            "category": prod_category,
            "description": f"Freshly baked {prod_name.lower()} using traditional methods",
            "size": random.choice(["Small", "Medium", "Large", "Family", "Slice", "Piece", "Box of 6", "Box of 12"]),
            "weight_g": random.choice([60, 90, 120, 250, 500, 800, 1200]),
            "price": price_value,
            "cost": round(price_value * random.uniform(0.3, 0.55), 2),
            "currency": "SAR",
            "calories": random.randint(60, 650),
            "allergens": random.sample(["Gluten", "Dairy", "Eggs", "Nuts", "Peanuts", "Soy", "Sesame", "Sulphites"], k=random.randint(1, 4)),
            "dietary": random.sample(["Vegetarian", "Halal", "Sugar-Free", "Gluten-Free", "Egg-Free", "Low-Sugar"], k=random.randint(1, 3)),
            "shelf_life_days": random.choice([1, 2, 3, 5, 7, 14]),
            "storage": random.choice(["Room temperature", "Refrigerated", "Keep dry", "Serve warm"]),
            "preparation_minutes": random.randint(0, 180),
            "requires_preorder": prod_category in ("Cakes",) and random.choice([False, False, True]),
            "is_signature": random.choice([False, False, True]),
            "available": random.choice([True, True, True, True, False]),
            "stock_quantity": stock,
            "daily_production_target": random.randint(10, 150),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 400))),
        }

    @keyword("Generate Bakery Recipe")
    def generate_bakery_recipe(self, name=None, category=None, yield_units=None, ingredients=None):
        """Generates a bakery recipe with ingredient quantities, steps, timings and yield.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``yield_units`` (default ``None``): Optional yield units value; the default or a generated value is used when omitted.
        - ``ingredients`` (default ``None``): Optional ingredients value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``recipe_id``, ``recipe_code``, ``name``, ``category``, ``yield_units``, ``yield_unit_type``, ``ingredients``, ``ingredients_count``, ``total_dough_weight_g``, ``prep_minutes``, ``proof_minutes``, ``bake_minutes``, ``bake_temperature_c``, ``total_minutes``, ``difficulty``, ``steps``, ``allergens``, ``vegetarian``, ``cost_per_batch``, ``currency``, ``chef``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Bakery Recipe |
        """
        category = category or random.choice(self.CATEGORIES)
        recipe_name = name or f"{random.choice(['Classic', 'Artisan', 'Golden', 'Traditional', 'Signature', 'Whole Wheat'])} {random.choice(['Sourdough', 'Butter', 'Chocolate', 'Vanilla', 'Date', 'Pistachio', 'Cheese'])} {random.choice(['Bread', 'Cake', 'Croissant', 'Cookie', 'Cupcake', 'Tart'])}"
        units = int(yield_units) if yield_units is not None else random.choice([12, 20, 24, 30, 50, 80])
        ingredient_pool = [
            ("Bread Flour", "kg", (1.0, 8.0)), ("All-Purpose Flour", "kg", (0.5, 6.0)), ("Sugar", "kg", (0.2, 2.5)),
            ("Butter", "kg", (0.2, 2.0)), ("Eggs", "piece", (2, 30)), ("Milk", "litre", (0.3, 3.0)),
            ("Yeast", "g", (5, 80)), ("Salt", "g", (5, 50)), ("Vanilla Extract", "ml", (5, 60)),
            ("Cocoa Powder", "kg", (0.1, 1.0)), ("Pistachio Paste", "kg", (0.1, 0.8)), ("Date Paste", "kg", (0.2, 1.5)),
        ]
        chosen = ingredients or random.sample([i[0] for i in ingredient_pool], k=min(len([i[0] for i in ingredient_pool]), random.randint(4, 7)))
        lines = []
        for name_item in chosen:
            found = next((i for i in ingredient_pool if i[0].lower() == str(name_item).lower()), None) or (str(name_item), "g", (50, 1000))
            qty = round(random.uniform(found[2][0], found[2][1]), 2 if found[1] == "kg" else 1)
            lines.append({"ingredient": found[0], "quantity": qty, "unit": found[1]})
        return {
            "recipe_id": f"rcp_{secrets.token_hex(4)}",
            "recipe_code": f"BR-{random.randint(1000, 9999)}",
            "name": recipe_name,
            "category": category,
            "yield_units": units,
            "yield_unit_type": random.choice(["pieces", "loaves", "slices", "boxes", "trays"]),
            "ingredients": lines,
            "ingredients_count": len(lines),
            "total_dough_weight_g": random.randint(500, 8000),
            "prep_minutes": random.randint(15, 120),
            "proof_minutes": random.choice([0, 30, 45, 60, 90, 120, 720, 1440]) if "Bread" in category or "Croissant" in category else 0,
            "bake_minutes": random.randint(8, 75),
            "bake_temperature_c": random.choice([160, 170, 180, 190, 200, 210, 220, 230]),
            "total_minutes": random.randint(30, 260),
            "difficulty": random.choice(["Easy", "Medium", "Advanced"]),
            "steps": random.sample(["Mix dry ingredients", "Cream butter and sugar", "Add wet ingredients", "Knead until smooth", "Fold gently", "Proof until doubled", "Shape and score", "Bake until golden", "Cool on rack", "Decorate or glaze"], k=random.randint(4, 7)),
            "allergens": random.sample(["Gluten", "Dairy", "Eggs", "Nuts", "Sesame", "Soy"], k=random.randint(1, 4)),
            "vegetarian": random.choice([True, True, False]),
            "cost_per_batch": round(random.uniform(12, 180), 2),
            "currency": "SAR",
            "chef": self._person(),
            "status": random.choice(["active", "active", "draft", "seasonal", "archived"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 300))),
        }

    @keyword("Generate Custom Cake Order")
    def generate_custom_cake_order(self, customer_name=None, occasion=None, flavor=None, servings=None, pickup_days_from_now=None, status=None):
        """Generates a custom cake order with flavor, filling, icing, message, price and pickup.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``occasion`` (default ``None``): Optional occasion value; the default or a generated value is used when omitted.
        - ``flavor`` (default ``None``): Optional flavor value; the default or a generated value is used when omitted.
        - ``servings`` (default ``None``): Optional servings value; the default or a generated value is used when omitted.
        - ``pickup_days_from_now`` (default ``None``): Optional day offset from today for the pickup date.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``occasion``, ``flavor``, ``filling``, ``icing``, ``color_scheme``, ``servings``, ``tiers``, ``shape``, ``size_inch``, ``message_on_cake``, ``custom_topper``, ``candles``, ``extras``, ``base_price``, ``extras_total``, ``subtotal``, ``deposit_paid``, ``balance_due``, ``vat``, ``total``, ``currency``, ``pickup_date``, ``pickup_time``, ``delivery_method``, ``delivery_address``, ``design_notes``, ``allergy_notes``, ``status``, ``assigned_baker``, ``created_at``.

        Example:
        | ${result}= | Generate Custom Cake Order |
        """
        occasion = occasion or random.choice(self.OCCASIONS)
        if occasion not in self.OCCASIONS:
            occasion = random.choice(self.OCCASIONS)
        flavor = flavor or random.choice(self.FLAVORS)
        if flavor not in self.FLAVORS:
            flavor = random.choice(self.FLAVORS)
        servings = int(servings) if servings is not None else random.choice([6, 8, 10, 12, 16, 20, 30, 50, 80])
        day = date.today() + timedelta(days=int(pickup_days_from_now) if pickup_days_from_now is not None else random.choice([1, 2, 3, 5, 7, 14]))
        tiers = 1 if servings <= 12 else (2 if servings <= 30 else 3)
        base_price = round(servings * random.uniform(12, 35) + tiers * 150, 2)
        extras_total = 0.0
        extras = []
        for extra, cost in random.sample([("Edible photo", 80), ("Fresh flowers", 120), ("Gold leaf", 150), ("Cake topper", 60), ("Fruit topping", 70), ("Macarons", 100)], k=random.randint(0, 3)):
            extras.append({"extra": extra, "price": cost})
            extras_total += cost
        subtotal = round(base_price + extras_total, 2)
        deposit = round(subtotal * 0.5, 2)
        vat = round(subtotal * 0.15, 2)
        message = random.choice(["Happy Birthday!", "Congratulations!", "Best Wishes", "Happy Anniversary", "Mabrook", "كل عام وأنتم بخير", ""])
        return {
            "order_id": f"ck_{secrets.token_hex(5)}",
            "order_number": f"CAKE-{day.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "occasion": occasion,
            "flavor": flavor,
            "filling": random.choice(self.FILLINGS),
            "icing": random.choice(self.ICINGS),
            "color_scheme": random.choice(["White & Gold", "Pink & White", "Chocolate & Cream", "Sage & White", "Blue & Silver", "Red & White", "Black & Gold"]),
            "servings": servings,
            "tiers": tiers,
            "shape": random.choice(["Round", "Square", "Rectangle", "Heart", "Number/Letter", "Tiered Round"]),
            "size_inch": random.choice(["6 inch", "8 inch", "10 inch", "12 inch", "14 inch", "Two-tier", "Three-tier"]),
            "message_on_cake": message,
            "custom_topper": random.choice([True, False]),
            "candles": random.choice([True, False]),
            "extras": extras,
            "base_price": base_price,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "deposit_paid": deposit,
            "balance_due": round(subtotal - deposit, 2),
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "pickup_date": day.isoformat(),
            "pickup_time": random.choice(["10:00", "12:00", "14:00", "16:00", "18:00", "20:00"]),
            "delivery_method": random.choice(self.DELIVERY_METHODS),
            "delivery_address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {random.choice(self.CITIES)}" if random.random() < 0.5 else None,
            "design_notes": random.choice(["", "Match invitation colors", "Add name in gold", "Simple elegant design", "Photo print on top", "Buttercream flowers"]),
            "allergy_notes": random.choice(["", "Nut-free required", "Gluten-free", "No dairy"]),
            "status": status or random.choice(self.ORDER_STATUSES),
            "assigned_baker": self._person(),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 120))),
        }

    @keyword("Generate Daily Production Batch")
    def generate_daily_production_batch(self, product=None, quantity=None, production_date=None, status=None):
        """Generates a daily bakery production batch with schedule, yield, waste and status.

        Arguments:
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``production_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_number``, ``product_id``, ``product_name``, ``category``, ``production_date``, ``planned_quantity``, ``produced_quantity``, ``waste_quantity``, ``sold_quantity``, ``packed_quantity``, ``start_time``, ``mix_start_time``, ``proof_start_time``, ``bake_start_time``, ``bake_duration_minutes``, ``cooling_minutes``, ``ready_time``, ``oven``, ``baker``, ``recipe_id``, ``ingredient_lot_used``, ``qc_passed``, ``qc_notes``, ``status``, ``cost_total``, ``currency``, ``notes``.

        Example:
        | ${result}= | Generate Daily Production Batch |
        """
        product = product or self.generate_bakery_product()
        qty = int(quantity) if quantity is not None else int(product.get("daily_production_target", 50))
        day = date.fromisoformat(str(production_date)[:10]) if production_date else date.today()
        start = datetime(day.year, day.month, day.day, random.choice([4, 5, 6, 7, 8]), random.choice([0, 15, 30]), tzinfo=timezone.utc)
        bake_min = random.randint(15, 120)
        cool_min = random.randint(15, 60)
        produced = random.randint(int(qty * 0.8), qty)
        waste = random.randint(0, max(1, int(produced * 0.05)))
        return {
            "batch_id": f"btc_{secrets.token_hex(4)}",
            "batch_number": f"PB-{day.strftime('%y%m%d')}-{random.randint(1, 99):02d}",
            "product_id": product.get("product_id"),
            "product_name": product.get("name"),
            "category": product.get("category"),
            "production_date": day.isoformat(),
            "planned_quantity": qty,
            "produced_quantity": produced,
            "waste_quantity": waste,
            "sold_quantity": max(0, produced - waste - random.randint(0, 15)),
            "packed_quantity": max(0, produced - waste),
            "start_time": start.strftime("%H:%M"),
            "mix_start_time": start.strftime("%H:%M"),
            "proof_start_time": (start + timedelta(minutes=random.choice([0, 30, 45, 60]))).strftime("%H:%M"),
            "bake_start_time": (start + timedelta(minutes=60)).strftime("%H:%M"),
            "bake_duration_minutes": bake_min,
            "cooling_minutes": cool_min,
            "ready_time": (start + timedelta(minutes=60 + bake_min + cool_min)).strftime("%H:%M"),
            "oven": random.choice(["Deck Oven 1", "Deck Oven 2", "Convection Oven", "Rotary Oven", "Proofer 1"]),
            "baker": self._person(),
            "recipe_id": f"rcp_{secrets.token_hex(3)}",
            "ingredient_lot_used": f"LOT-{random.randint(10000, 99999)}",
            "qc_passed": random.choice([True, True, True, False]),
            "qc_notes": random.choice(["", "Good rise", "Color slightly uneven", "Weight within tolerance", "Check proofing time"]),
            "status": status or random.choice(self.BATCH_STATUSES),
            "cost_total": round(produced * float(product.get("cost", 3)), 2),
            "currency": "SAR",
            "notes": random.choice(["", "Wholesale order", "Promotion stock", "Use remaining dough", "Extra batch for event"]),
        }

    @keyword("Generate Ingredient Stock Item")
    def generate_ingredient_stock_item(self, ingredient=None, supplier=None, quantity=None):
        """Generates a bakery ingredient stock record with quantity, cost, expiry and reorder.

        Arguments:
        - ``ingredient`` (default ``None``): Optional ingredient value; the default or a generated value is used when omitted.
        - ``supplier`` (default ``None``): Optional supplier value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.

        Returns:
        Dictionary with keys: ``stock_id``, ``sku``, ``ingredient``, ``category``, ``quantity``, ``unit``, ``reserved_quantity``, ``available_quantity``, ``reorder_level``, ``reorder_needed``, ``batch_number``, ``expiry_date``, ``storage_location``, ``storage_temperature_c``, ``cost_per_unit``, ``total_value``, ``currency``, ``supplier``, ``received_date``, ``halal_certified``, ``organic``, ``status``.

        Example:
        | ${result}= | Generate Ingredient Stock Item |
        """
        ingredient = ingredient or random.choice(["Bread Flour", "All-Purpose Flour", "Sugar", "Butter", "Milk", "Eggs", "Yeast", "Salt", "Cocoa Powder", "Pistachio Paste", "Date Paste", "Vanilla Extract", "Cream", "Chocolate"])
        units = {"Flour": "kg", "Sugar": "kg", "Butter": "kg", "Cocoa Powder": "kg", "Pistachio Paste": "kg", "Date Paste": "kg", "Milk": "litre", "Cream": "litre", "Eggs": "piece", "Yeast": "g", "Salt": "g", "Vanilla Extract": "ml", "Chocolate": "kg"}
        unit = next((v for k, v in units.items() if k.lower() in str(ingredient).lower()), "kg")
        qty = round(float(quantity), 2) if quantity is not None else round(random.uniform(5, 500), 2)
        reorder = {"kg": random.choice([10, 20, 50]), "litre": random.choice([10, 20, 50]), "piece": random.choice([50, 100, 200]), "g": random.choice([500, 1000, 5000]), "ml": random.choice([500, 1000, 5000])}.get(unit, 20)
        cost_per_unit = round(random.uniform(2, 95), 2)
        return {
            "stock_id": f"ing_{secrets.token_hex(4)}",
            "sku": f"ING-{random.randint(10000, 99999)}",
            "ingredient": ingredient,
            "category": random.choice(["Flour & Grains", "Dairy", "Sweeteners", "Fats", "Leavening", "Flavorings", "Fruits & Nuts", "Chocolate"]),
            "quantity": qty,
            "unit": unit,
            "reserved_quantity": round(min(qty, random.uniform(0, qty * 0.15)), 2),
            "available_quantity": round(qty - min(qty, random.uniform(0, qty * 0.15)), 2),
            "reorder_level": reorder,
            "reorder_needed": qty <= reorder,
            "batch_number": f"LOT-{random.randint(10000, 99999)}",
            "expiry_date": (date.today() + timedelta(days=random.randint(2, 240))).isoformat(),
            "storage_location": random.choice(["Dry Store A", "Dry Store B", "Cold Room 1", "Cold Room 2", "Freezer 1", "Bakery Shelf"]),
            "storage_temperature_c": random.choice([-18, 4, 8, 18, 22]),
            "cost_per_unit": cost_per_unit,
            "total_value": round(qty * cost_per_unit, 2),
            "currency": "SAR",
            "supplier": supplier or random.choice(["Saudi Flour Mills", "Gulf Dairy Co.", "Riyadh Baking Supplies", "Imported Ingredients", "Local Farms"]),
            "received_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "halal_certified": random.choice([True, True, True]),
            "organic": random.choice([False, False, True]),
            "status": "out_of_stock" if qty <= 0 else random.choice(["in_stock", "in_stock", "in_stock", "low_stock", "expired", "on_order"]),
        }

    @keyword("Generate Bakery Delivery")
    def generate_bakery_delivery(self, order=None, customer_name=None, city=None, driver_name=None, status=None):
        """Generates a bakery delivery with items, driver, schedule, fees and status.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``driver_name`` (default ``None``): Optional driver name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_number``, ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``city``, ``delivery_address``, ``items``, ``packaging``, ``driver_name``, ``driver_phone``, ``vehicle``, ``dispatch_at``, ``window_start``, ``window_end``, ``window_minutes``, ``expected_delivery_at``, ``temperature_c``, ``is_fragile``, ``delivery_fee``, ``currency``, ``status``, ``proof_of_delivery``, ``recipient_signature``, ``notes``, ``description``, ``quantity``.

        Example:
        | ${result}= | Generate Bakery Delivery |
        """
        order = order or self.generate_custom_cake_order()
        city = city or random.choice(self.CITIES)
        dispatch = self._now() + timedelta(hours=random.randint(1, 36))
        window = random.choice([30, 45, 60, 90, 120])
        return {
            "delivery_id": f"bdl_{secrets.token_hex(4)}",
            "delivery_number": f"BD-{random.randint(100000, 999999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "customer_name": customer_name or order.get("customer_name"),
            "customer_phone": order.get("customer_phone", f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}"),
            "city": city,
            "delivery_address": order.get("delivery_address") or f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {city}",
            "items": order.get("items", [{"description": order.get("flavor", "Cake") + " Cake", "quantity": 1}]),
            "packaging": random.choice(["Cake box with ribbon", "Insulated bag", "Rigid cake box", "Gift box", "Paper bag"]),
            "driver_name": driver_name or self._person(),
            "driver_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "vehicle": random.choice(["Refrigerated Van 1", "Delivery Van 1", "Motorbike 1", "Pickup 1"]),
            "dispatch_at": self._iso(dispatch),
            "window_start": self._iso(dispatch),
            "window_end": self._iso(dispatch + timedelta(minutes=window)),
            "window_minutes": window,
            "expected_delivery_at": self._iso(dispatch + timedelta(minutes=random.randint(15, window))),
            "temperature_c": round(random.uniform(1, 8), 1),
            "is_fragile": True,
            "delivery_fee": round(random.uniform(0, 60), 2),
            "currency": "SAR",
            "status": status or random.choice(["scheduled", "scheduled", "packed", "dispatched", "in_transit", "delivered", "delivered", "failed"]),
            "proof_of_delivery": random.choice([True, True, False]),
            "recipient_signature": random.choice([True, False]),
            "notes": random.choice(["", "Call 10 minutes before", "Keep cake upright", "Deliver to event coordinator", "Fragile - do not stack"]),
        }

    @keyword("Generate Bakery Review")
    def generate_bakery_review(self, customer_name=None, rating=None, product=None):
        """Generates a bakery customer review with ratings, comment and response.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``rating`` (default ``None``): Optional review/test rating override.
        - ``product`` (default ``None``): Optional recycled commodity product override.

        Returns:
        Dictionary with keys: ``review_id``, ``customer_name``, ``product_id``, ``product_name``, ``rating``, ``taste_rating``, ``freshness_rating``, ``service_rating``, ``value_rating``, ``comment``, ``recommended``, ``verified_purchase``, ``visit_date``, ``created_at``, ``bakery_response``, ``helpful_count``, ``status``.

        Example:
        | ${result}= | Generate Bakery Review |
        """
        rating = int(rating) if rating is not None else random.choice([2, 3, 4, 4, 5, 5, 5])
        product = product or self.generate_bakery_product()
        comments = {
            1: ["Stale product and poor service.", "Order was wrong and late."],
            2: ["Taste was okay but expensive.", "Cake was dry and delivery was late."],
            3: ["Good taste, average service.", "Nice pastries but limited options."],
            4: ["Fresh and delicious!", "Loved the croissants, will come back.", "Great cake for our event."],
            5: ["Best bakery in town!", "Absolutely delicious and beautifully presented!", "Outstanding service and freshness!"],
        }
        return {
            "review_id": f"brv_{secrets.token_hex(4)}",
            "customer_name": customer_name or self._person(),
            "product_id": product.get("product_id"),
            "product_name": product.get("name"),
            "rating": rating,
            "taste_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "freshness_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "service_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "value_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "comment": random.choice(comments.get(rating, comments[4])),
            "recommended": rating >= 4,
            "verified_purchase": random.choice([True, True, False]),
            "visit_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
            "bakery_response": random.choice([None, None, "Thank you for your feedback!", "We hope to see you again soon.", "We are sorry and will contact you."]),
            "helpful_count": random.randint(0, 60),
            "status": random.choice(["published", "published", "pending_moderation", "hidden"]),
        }
