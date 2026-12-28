import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ChocolateShopDataGenerator:
    """
    Robot Framework library for chocolate shop/chocolatier test data: shops,
    products, gift boxes, production batches, orders, tastings, workshops and
    subscriptions.

    Examples:
    | ${shop}= | Generate Chocolate Shop | city=Riyadh |
    | ${product}= | Generate Chocolate Product | category=Truffles |
    | ${order}= | Generate Chocolate Order | items_count=4 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CHOCOLATE_TYPES = ["Dark 70%", "Dark 85%", "Milk 38%", "White Chocolate", "Ruby Chocolate", "Gold Caramel", "Sugar-Free Dark", "Vegan Dark", "Hazelnut Praline", "Pistachio Cream", "Salted Caramel", "Dates & Tahini"]
    PRODUCT_CATEGORIES = ["Truffles", "Pralines", "Bars", "Gift Boxes", "Seasonal", "Dates & Chocolate", "Hot Chocolate", "Hampers", "Wedding Favors", "Kids Selection"]
    BOX_SIZES = [4, 6, 9, 12, 16, 24, 32, 48]
    FLAVORS = ["Sea Salt Caramel", "Pistachio", "Hazelnut Crunch", "Raspberry", "Coffee", "Mint", "Orange", "Cardamom", "Saffron", "Date & Tahini", "Almond", "Coconut", "Passion Fruit", "Rose", "Ginger", "Chilli"]
    FILLINGS = ["Ganache", "Praline", "Caramel", "Nougat", "Truffle cream", "Whole nut", "Marzipan", "Liquid caramel", "Pistachio paste", "Date paste"]
    ORIGINS = ["Belgium", "Switzerland", "Ecuador", "Ghana", "Ivory Coast", "Madagascar", "Peru", "Local Blend", "Saudi Arabia"]
    PACKAGING_TYPES = ["Rigid Gift Box", "Ribbon Box", "Kraft Box", "Luxury Magnetic Box", "Clear Box", "Tin", "Pouch", "Hamper Basket", "Envelope Box"]
    ORDER_STATUSES = ["placed", "confirmed", "preparing", "packing", "ready", "out_for_delivery", "delivered", "delivered", "completed", "cancelled", "refunded"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer", "Gift Card"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SHOP_NAMES = ["Chocolate Atelier", "Cocoa House", "Sweet Cacao", "Riyadh Chocolatier", "La Chocolaterie", "Dark & Gold", "Cocoa Bloom", "Praline Boutique"]
    PRODUCT_NAMES = ["Royal Praline Box", "Dark Truffle Selection", "Date & Tahini Bar", "Sea Salt Caramel Bites", "Pistachio Cream Bar", "Luxury Belgian Box", "Coffee Truffles", "Saffron Chocolate", "Raspberry Dark Bar", "Kids Chocolate Tin", "Hot Cocoa Set", "Wedding Favor Box"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ChocolateShopDataGenerator.FIRST_NAMES)} {random.choice(ChocolateShopDataGenerator.LAST_NAMES)}"

    @keyword("Get Chocolate Types")
    def get_chocolate_types(self):
        """Returns supported chocolate types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Chocolate Types |
        """
        return list(self.CHOCOLATE_TYPES)

    @keyword("Get Chocolate Product Categories")
    def get_chocolate_product_categories(self):
        """Returns supported chocolate product categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Chocolate Product Categories |
        """
        return list(self.PRODUCT_CATEGORIES)

    @keyword("Generate Chocolate Shop")
    def generate_chocolate_shop(self, name=None, city=None, status=None):
        """Generates a chocolate shop with location, production kitchen, products, tasting room and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``head_chocolatier``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``opened_year``, ``shop_area_sqm``, ``production_kitchen``, ``seating_capacity``, ``tasting_room``, ``workshop_room``, ``cafe``, ``chocolate_types``, ``product_categories``, ``products_count``, ``self_produced``, ``single_origin``, ``sugar_free_options``, ``vegan_options``, ``gift_packaging``, ``custom_messages``, ``corporate_gifts``, ``wedding_favors``, ``delivery``, ``pickup``, ``online_shop``, ``opening_hours``, ``average_price``, ``gift_box_price``, ``currency``, ``staff_count``, ``chocolatiers_count``, ``pastry_chefs_count``, ``cocoa_temperature_room``, ``tempering_machines``, ``moulds_count``, ``awards``, ``rating``, ``reviews_count``, ``loyalty_program``, ``gift_cards``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chocolate Shop |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SHOP_NAMES)} {city}"
        return {
            "shop_id": f"choc_{secrets.token_hex(4)}",
            "shop_code": f"CH-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "head_chocolatier": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@chocolate.example.sa",
            "opened_year": random.randint(2012, 2024),
            "shop_area_sqm": round(random.uniform(40, 450), 1),
            "production_kitchen": random.choice([True, True, False]),
            "seating_capacity": random.randint(0, 60) if random.random() < 0.6 else 0,
            "tasting_room": random.choice([True, True, False]),
            "workshop_room": random.choice([True, False]),
            "cafe": random.choice([True, False]),
            "chocolate_types": random.sample(self.CHOCOLATE_TYPES, k=random.randint(4, 9)),
            "product_categories": random.sample(self.PRODUCT_CATEGORIES, k=random.randint(4, 8)),
            "products_count": random.randint(12, 90),
            "self_produced": random.choice([True, True, False]),
            "single_origin": random.choice([True, True, False]),
            "sugar_free_options": random.choice([True, True, False]),
            "vegan_options": random.choice([True, False]),
            "gift_packaging": random.choice([True, True, True]),
            "custom_messages": random.choice([True, True, False]),
            "corporate_gifts": random.choice([True, True, False]),
            "wedding_favors": random.choice([True, False]),
            "delivery": random.choice([True, True, False]),
            "pickup": True,
            "online_shop": random.choice([True, True, False]),
            "opening_hours": random.choice(["09:00-23:00", "10:00-22:00", "08:00-00:00", "10:00-00:00", "12:00-01:00"]),
            "average_price": round(random.uniform(18, 85), 2),
            "gift_box_price": round(random.uniform(85, 380), 2),
            "currency": "SAR",
            "staff_count": random.randint(3, 30),
            "chocolatiers_count": random.randint(1, 8),
            "pastry_chefs_count": random.randint(0, 5),
            "cocoa_temperature_room": random.choice([True, True, False]),
            "tempering_machines": random.randint(1, 8),
            "moulds_count": random.randint(20, 400),
            "awards": random.sample(["Best Chocolate Shop Riyadh", "Great Taste Award", "Salon du Chocolat", "Local Brand Award", "None"], k=random.randint(0, 2)),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(20, 3500),
            "loyalty_program": random.choice([True, True, False]),
            "gift_cards": random.choice([True, False]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Bean-to-bar producer", "Famous for date chocolate", "Hosts tasting events", "Corporate gifting popular", "New seasonal collection"]),
        }

    @keyword("Generate Chocolate Product")
    def generate_chocolate_product(self, shop=None, category=None, price=None, status=None):
        """Generates a chocolate product with type, origin, cocoa, fillings, allergens, pricing and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``name``, ``category``, ``chocolate_type``, ``cocoa_percent``, ``origin``, ``flavors``, ``fillings``, ``description``, ``pieces_count``, ``net_weight_g``, ``dimensions_cm``, ``shop_id``, ``shop_name``, ``price``, ``cost``, ``margin_percent``, ``currency``, ``vat_percent``, ``shelf_life_days``, ``storage_temperature_c``, ``allergens``, ``dietary_tags``, ``nut_free``, ``sugar_free``, ``packaging_type``, ``packaging_color``, ``ribbon_color``, ``custom_message_available``, ``gift_box``, ``limited_edition``, ``seasonal``, ``handmade``, ``image_url``, ``stock_available``, ``stock_quantity``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chocolate Product |
        """
        shop = shop or self.generate_chocolate_shop()
        category = category or random.choice(self.PRODUCT_CATEGORIES)
        if category not in self.PRODUCT_CATEGORIES:
            category = "Truffles"
        cost = round(random.uniform(8, 130), 2)
        selling = round(float(price), 2) if price is not None else round(cost * random.uniform(2.0, 3.2), 2)
        is_bar = category == "Bars" or "Bar" in random.choice(self.PRODUCT_NAMES)
        return {
            "product_id": f"chp_{secrets.token_hex(4)}",
            "sku": f"CHO-{random.randint(10000, 99999)}",
            "name": random.choice(self.PRODUCT_NAMES),
            "category": category,
            "chocolate_type": random.choice(self.CHOCOLATE_TYPES),
            "cocoa_percent": random.choice([33, 38, 45, 54, 64, 70, 72, 80, 85, 90, 92]),
            "origin": random.choice(self.ORIGINS),
            "flavors": random.sample(self.FLAVORS, k=random.randint(1, 3)),
            "fillings": random.sample(self.FILLINGS, k=random.randint(1, 2)),
            "description": random.choice(["Rich ganache with a smooth finish", "Handmade artisan truffles", "Crisp praline center", "Single-origin dark bar", "Luxury gifting selection", "Made with local dates", "Seasonal limited edition"]),
            "pieces_count": random.choice(self.BOX_SIZES) if category in ("Gift Boxes", "Truffles", "Pralines") else 1,
            "net_weight_g": random.choice([50, 80, 100, 120, 150, 200, 250, 400, 500, 750]),
            "dimensions_cm": f"{random.randint(8, 30)}x{random.randint(5, 22)}x{random.randint(2, 8)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "price": selling,
            "cost": cost,
            "margin_percent": round((selling - cost) * 100.0 / max(0.01, selling), 1),
            "currency": "SAR",
            "vat_percent": 15,
            "shelf_life_days": random.choice([30, 60, 90, 120, 180, 270, 365]),
            "storage_temperature_c": random.choice([12, 14, 16, 18, 20]),
            "allergens": random.sample(["Milk", "Nuts", "Soy", "Gluten", "Sesame", "Eggs", "Sulphites"], k=random.randint(1, 4)),
            "dietary_tags": random.sample(["Halal", "Vegan", "Sugar-Free", "Gluten-Free", "Organic", "Single Origin", "Fairtrade"], k=random.randint(1, 4)),
            "nut_free": random.choice([False, False, True]),
            "sugar_free": "Sugar-Free" in random.choice(self.CHOCOLATE_TYPES) or random.choice([False, False, True]),
            "packaging_type": random.choice(self.PACKAGING_TYPES),
            "packaging_color": random.choice(["Gold", "Black", "White", "Red", "Green", "Navy", "Kraft", "Rose Gold"]),
            "ribbon_color": random.choice(["Gold", "Red", "Black", "White", "Pink", "None"]),
            "custom_message_available": random.choice([True, True, False]),
            "gift_box": category in ("Gift Boxes", "Hampers", "Wedding Favors") or random.choice([False, False, True]),
            "limited_edition": random.choice([False, False, False, True]),
            "seasonal": category == "Seasonal" or random.choice([False, False, True]),
            "handmade": random.choice([True, True, False]),
            "image_url": f"https://cdn.chocolate.example.sa/products/{secrets.token_hex(3)}.jpg",
            "stock_available": random.choice([True, True, True, False]),
            "stock_quantity": random.randint(0, 500),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(0, 1200),
            "status": status or random.choice(["active", "active", "active", "active", "seasonal", "limited", "sold_out", "archived"]),
            "notes": random.choice(["", "Best seller", "Great gift", "New flavor", "Limited batch", "Contains nuts", "Local favorite"]),
        }

    @keyword("Generate Chocolate Gift Box")
    def generate_chocolate_gift_box(self, shop=None, customer_name=None, box_size=None, status=None):
        """Generates a curated chocolate gift box with pieces, packaging, personalization and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``box_size`` (default ``None``): Optional box size value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``box_id``, ``box_code``, ``name``, ``shop_id``, ``shop_name``, ``customer_name``, ``box_size``, ``pieces_count``, ``assortment``, ``categories_included``, ``chocolate_types``, ``packaging_type``, ``packaging_color``, ``ribbon``, ``personalized_message``, ``message_card``, ``occassion``, ``nut_free``, ``sugar_free``, ``price``, ``packaging_cost``, ``vat``, ``total``, ``currency``, ``preparation_hours``, ``delivery_included``, ``gift_wrap``, ``bulk_order``, ``return_gift_policy``, ``image_url``, ``orders_count``, ``rating``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chocolate Gift Box |
        """
        shop = shop or self.generate_chocolate_shop()
        size = int(box_size) if box_size is not None else random.choice(self.BOX_SIZES)
        if size not in self.BOX_SIZES:
            size = 12
        products = [random.choice(self.PRODUCT_CATEGORIES) for _ in range(min(4, size))]
        assorted = [{"flavor": random.choice(self.FLAVORS), "chocolate_type": random.choice(self.CHOCOLATE_TYPES), "count": 1} for _ in range(min(size, 8))]
        base = size * random.uniform(7, 20)
        packaging_cost = random.uniform(15, 90)
        price = round(base * random.uniform(1.25, 1.6) + packaging_cost, 2)
        vat = round(price * 0.15, 2)
        return {
            "box_id": f"chgb_{secrets.token_hex(4)}",
            "box_code": f"BOX-{random.randint(100000, 999999)}",
            "name": random.choice(["Classic Gift Box", "Signature Selection", "Luxury Collection", "Date & Chocolate Hamper", "Corporate Gift Box", "Thank You Box", "Celebration Box", "Round Praline Box"]),
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "customer_name": customer_name or self._person(),
            "box_size": size,
            "pieces_count": size,
            "assortment": assorted,
            "categories_included": products,
            "chocolate_types": random.sample(self.CHOCOLATE_TYPES, k=min(3, len(self.CHOCOLATE_TYPES))),
            "packaging_type": random.choice(self.PACKAGING_TYPES),
            "packaging_color": random.choice(["Gold", "Black", "White", "Red", "Navy", "Kraft"]),
            "ribbon": random.choice(["Gold satin", "Black satin", "Red satin", "White", "None"]),
            "personalized_message": random.choice([None, None, "Happy Birthday!", "Congratulations!", "Thank You!", "With Love", "Eid Mubarak", "Best Wishes"]),
            "message_card": random.choice([True, True, False]),
            "occassion": random.choice(["Birthday", "Wedding", "Corporate Gift", "Thank You", "Eid", "Anniversary", "Graduation", "General"]),
            "nut_free": random.choice([False, False, True]),
            "sugar_free": random.choice([False, False, True]),
            "price": price,
            "packaging_cost": round(packaging_cost, 2),
            "vat": vat,
            "total": round(price + vat, 2),
            "currency": "SAR",
            "preparation_hours": random.choice([2, 4, 6, 12, 24]),
            "delivery_included": random.choice([False, False, True]),
            "gift_wrap": random.choice([True, True, False]),
            "bulk_order": size >= 24,
            "return_gift_policy": random.choice(["Exchange within 24h", "No returns", "24h for damaged items"]),
            "image_url": f"https://cdn.chocolate.example.sa/boxes/{secrets.token_hex(3)}.jpg",
            "orders_count": random.randint(0, 500),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "status": status or random.choice(["active", "active", "active", "seasonal", "out_of_stock", "discontinued"]),
            "notes": random.choice(["", "Customer favorite", "Ideal for corporate gifts", "Includes gold card", "Custom logo available", "Limited edition wrap"]),
        }

    @keyword("Generate Chocolate Batch")
    def generate_chocolate_batch(self, product=None, shop=None, status=None):
        """Generates a chocolate production batch with recipe, tempering, quantities, QC and status.

        Arguments:
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_number``, ``product_id``, ``product_name``, ``product_category``, ``shop_id``, ``shop_name``, ``production_date``, ``production_line``, ``chocolatier``, ``assistant``, ``chocolate_type``, ``cocoa_origin``, ``cocoa_percent``, ``recipe_code``, ``ingredients``, ``planned_kg``, ``yield_kg``, ``waste_kg``, ``yield_percent``, ``tempering_temperature_c``, ``melting_temperature_c``, ``cooling_temperature_c``, ``tempering_method``, ``mould_type``, ``pieces_produced``, ``tempering_cycles``, ``humidity_percent``, ``room_temperature_c``, ``qc_tested``, ``qc_passed``, ``qc_result``, ``qc_notes``, ``packaged``, ``packaged_units``, ``packaging_date``, ``expiry_date``, ``cost_per_kg``, ``total_cost``, ``currency``, ``status``, ``notes``, ``ingredient``, ``grams``.

        Example:
        | ${result}= | Generate Chocolate Batch |
        """
        product = product or self.generate_chocolate_product()
        shop = shop or self.generate_chocolate_shop()
        produced = date.today() - timedelta(days=random.randint(0, 20))
        planned_kg = round(random.uniform(2, 60), 1)
        yield_kg = round(planned_kg * random.uniform(0.88, 0.98), 1)
        wasted_kg = round(planned_kg - yield_kg, 1)
        return {
            "batch_id": f"chb_{secrets.token_hex(5)}",
            "batch_number": f"CHB-{produced.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "product_id": product.get("product_id"),
            "product_name": product.get("name"),
            "product_category": product.get("category"),
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "production_date": produced.isoformat(),
            "production_line": random.choice(["Line A", "Line B", "Artisan Kitchen", "Main Kitchen", "Small Batch Room"]),
            "chocolatier": self._person(),
            "assistant": self._person(),
            "chocolate_type": product.get("chocolate_type"),
            "cocoa_origin": product.get("origin"),
            "cocoa_percent": product.get("cocoa_percent"),
            "recipe_code": f"REC-{random.randint(10000, 99999)}",
            "ingredients": [{"ingredient": name, "grams": round(random.uniform(50, 8000), 1)} for name in random.sample(["Cocoa butter", "Cocoa mass", "Sugar", "Milk powder", "Cream", "Butter", "Pistachio paste", "Hazelnut paste", "Dates", "Tahini", "Vanilla", "Salt"], k=random.randint(3, 6))],
            "planned_kg": planned_kg,
            "yield_kg": yield_kg,
            "waste_kg": wasted_kg,
            "yield_percent": round(yield_kg * 100.0 / max(0.1, planned_kg), 1),
            "tempering_temperature_c": round(random.uniform(28.5, 32.0), 1),
            "melting_temperature_c": round(random.uniform(40, 50), 1),
            "cooling_temperature_c": round(random.uniform(16, 21), 1),
            "tempering_method": random.choice(["Tablinage", "Seeding", "Machine", "Vortex", "Hand-tempered"]),
            "mould_type": random.choice(["Square", "Round", "Bar", "Heart", "Easter", "Truffle", "Praline shell", "Date shell"]),
            "pieces_produced": random.randint(20, 1500),
            "tempering_cycles": random.randint(1, 4),
            "humidity_percent": random.randint(35, 55),
            "room_temperature_c": round(random.uniform(17, 22), 1),
            "qc_tested": random.choice([True, True, False]),
            "qc_passed": random.choice([True, True, True, False]),
            "qc_result": random.choice(["approved", "approved", "approved", "requires_retemper", "broken_snap", "fat_bloom", "sugar_bloom", "underfilled"]),
            "qc_notes": random.choice(["", "Glossy finish and crisp snap", "Slight bloom on batch edge", "Retempered 500g", "Texture smooth", "Mould release good"]),
            "packaged": random.choice([True, True, False]),
            "packaged_units": random.randint(10, 800) if random.choice([True, False]) else 0,
            "packaging_date": (produced + timedelta(days=random.randint(0, 2))).isoformat(),
            "expiry_date": (produced + timedelta(days=int(product.get("shelf_life_days", 90)))).isoformat(),
            "cost_per_kg": round(random.uniform(30, 220), 2),
            "total_cost": round(yield_kg * random.uniform(30, 220), 2),
            "currency": "SAR",
            "status": status or random.choice(["planned", "in_production", "tempering", "moulding", "cooling", "qc_pending", "completed", "completed", "and_QC_failed", "rework", "cancelled"]),
            "notes": random.choice(["", "Excellent temper", "Adjust room temperature", "New mould used", "Limited edition batch", "Requires retemper"]),
        }

    @keyword("Generate Chocolate Order")
    def generate_chocolate_order(self, shop=None, customer_name=None, items_count=None, days_from_now=None, status=None):
        """Generates a chocolate shop order with products, gift options, delivery, VAT, payment and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``shop_id``, ``shop_name``, ``shop_city``, ``customer_name``, ``customer_phone``, ``customer_email``, ``order_type``, ``channel``, ``items``, ``items_count``, ``line_count``, ``subtotal``, ``gift_wrap``, ``discount``, ``promo_code``, ``delivery_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``delivery_address``, ``delivery_city``, ``delivery_date``, ``delivery_time_slot``, ``gift_message``, ``gift_receipt``, ``sender_name``, ``recipient_name``, ``special_instructions``, ``corporate_invoice``, ``invoice_vat_number``, ``loyalty_points_earned``, ``loyalty_points_used``, ``rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Chocolate Order |
        """
        shop = shop or self.generate_chocolate_shop()
        customer_name = customer_name or self._person()
        count = int(items_count) if items_count is not None else random.randint(1, 8)
        items = []
        for _ in range(count):
            prod = self.generate_chocolate_product(shop=shop)
            qty = random.randint(1, 4)
            items.append({"product_id": prod["product_id"], "product_name": prod["name"], "category": prod["category"], "quantity": qty, "unit_price": float(prod["price"]), "line_total": round(qty * float(prod["price"]), 2), "gift_wrap": random.choice([False, False, True])})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        gift_wrap = round(random.uniform(0, 60), 2) if random.choice([True, False]) else 0.0
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        delivery = round(random.uniform(0, 45), 2) if random.choice([True, False]) else 0.0
        vat = round((subtotal + gift_wrap - discount) * 0.15, 2)
        total = round(subtotal + gift_wrap - discount + delivery + vat, 2)
        order_day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7]))
        return {
            "order_id": f"chord_{secrets.token_hex(5)}",
            "order_number": f"CHO-{order_day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "shop_city": shop.get("city"),
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "customer_email": f"order_{secrets.token_hex(3)}@example.sa",
            "order_type": random.choice(["Dine-in", "Pickup", "Delivery", "Corporate Gift", "Wedding Order", "Online"]),
            "channel": random.choice(["Walk-in", "Website", "Instagram", "WhatsApp", "Phone", "Corporate Account", "Delivery App"]),
            "items": items,
            "items_count": sum(i["quantity"] for i in items),
            "line_count": len(items),
            "subtotal": subtotal,
            "gift_wrap": gift_wrap,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "SWEET10", "GIFT15", "EID20"]),
            "delivery_fee": delivery,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded", "failed"]),
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {random.choice(self.DISTRICTS)}, {shop.get('city')}" if random.choice([True, False]) else None,
            "delivery_city": shop.get("city"),
            "delivery_date": order_day.isoformat(),
            "delivery_time_slot": random.choice(["10:00-13:00", "13:00-16:00", "16:00-19:00", "19:00-22:00", "ASAP"]),
            "gift_message": random.choice([None, None, "Happy Birthday!", "Thank You!", "Eid Mubarak", "Congratulations!"]),
            "gift_receipt": random.choice([True, False]),
            "sender_name": self._person() if random.choice([True, False]) else None,
            "recipient_name": self._person() if random.choice([True, False]) else None,
            "special_instructions": random.choice(["", "Keep cool", "Call before delivery", "Leave with reception", "No nuts", "Handle with care"]),
            "corporate_invoice": random.choice([False, False, True]),
            "invoice_vat_number": f"3{random.randint(100000000000, 999999999999)}03" if random.choice([False, False, True]) else None,
            "loyalty_points_earned": int(total / 10),
            "loyalty_points_used": random.choice([0, 0, 50, 100]),
            "rating": random.randint(3, 5) if random.choice([True, False]) else None,
            "status": status or random.choice(self.ORDER_STATUSES),
            "notes": random.choice(["", "Gift order", "Corporate client", "Urgent order", "Local delivery", "Customer will collect"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(0, 72))),
        }

    @keyword("Generate Chocolate Tasting")
    def generate_chocolate_tasting(self, shop=None, customer_name=None, chocolates_count=None, status=None):
        """Generates a chocolate tasting session with flights, tasting notes, ratings, price and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``chocolates_count`` (default ``None``): Optional number of chocolates items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tasting_id``, ``tasting_number``, ``shop_id``, ``shop_name``, ``customer_name``, ``party_size``, ``tasting_date``, ``start_time``, ``duration_minutes``, ``host_name``, ``samples_count``, ``samples``, ``includes_water``, ``includes_palette_cleanser``, ``includes_gift_discount``, ``guide_language``, ``seated``, ``price_per_person``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``favorite_sample``, ``would_recommend``, ``feedback``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Chocolate Tasting |
        """
        shop = shop or self.generate_chocolate_shop()
        customer_name = customer_name or self._person()
        count = int(chocolates_count) if chocolates_count is not None else random.randint(3, 6)
        samples = []
        for i, chocolate_type in enumerate(random.sample(self.CHOCOLATE_TYPES, k=min(count, len(self.CHOCOLATE_TYPES))), start=1):
            samples.append({
                "order": i,
                "name": f"{random.choice(self.FLAVORS)} {random.choice(['Truffle', 'Praline', 'Bar', 'Nougat'])}",
                "chocolate_type": chocolate_type,
                "cocoa_percent": random.choice([38, 55, 64, 70, 72, 80, 85, 90]),
                "origin": random.choice(self.ORIGINS),
                "aroma_notes": random.sample(["floral", "fruity", "nutty", "caramel", "spicy", "earthy", "vanilla", "coffee"], k=random.randint(1, 2)),
                "tasting_notes": random.sample(["smooth", "intense cocoa", "sweet finish", "crisp snap", "creamy", "fruity acidity", "roasted nuts", "hint of salt"], k=random.randint(1, 3)),
                "sweetness": random.randint(1, 5),
                "bitterness": random.randint(1, 5),
                "rating": random.randint(3, 5),
            })
        price = round(count * random.uniform(10, 28), 2)
        return {
            "tasting_id": f"chtst_{secrets.token_hex(5)}",
            "tasting_number": f"TST-{random.randint(100000, 999999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "customer_name": customer_name,
            "party_size": random.randint(1, 6),
            "tasting_date": date.today().isoformat(),
            "start_time": random.choice(["12:00", "14:00", "16:00", "17:00", "18:00", "19:00", "20:00"]),
            "duration_minutes": random.choice([30, 45, 60, 90]),
            "host_name": shop.get("head_chocolatier", self._person()),
            "samples_count": len(samples),
            "samples": samples,
            "includes_water": True,
            "includes_palette_cleanser": random.choice([True, True, False]),
            "includes_gift_discount": random.choice([True, False]),
            "guide_language": random.choice(["English", "Arabic", "Bilingual"]),
            "seated": random.choice([True, True, False]),
            "price_per_person": round(price / max(1, random.randint(1, 6)), 2),
            "total": price,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "pending"]),
            "favorite_sample": random.choice(samples)["name"] if samples else None,
            "would_recommend": random.choice([True, True, True, False]),
            "feedback": random.choice(["", "Loved the dark chocolate", "Great host", "Would buy gift box", "Too sweet", "Best tasting experience"]),
            "notes": random.choice(["", "Birthday tasting", "Corporate team", "Couple booking", "First time trying dark chocolate"]),
            "status": status or random.choice(["booked", "booked", "confirmed", "completed", "completed", "completed", "cancelled", "no_show"]),
        }

    @keyword("Generate Chocolate Workshop")
    def generate_chocolate_workshop(self, shop=None, days_from_now=None, status=None):
        """Generates a chocolate-making workshop with schedule, capacity, menu, pricing and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``workshop_id``, ``workshop_code``, ``title``, ``shop_id``, ``shop_name``, ``city``, ``instructor_name``, ``workshop_date``, ``start_time``, ``duration_minutes``, ``capacity``, ``booked_count``, ``available_spots``, ``waitlist_count``, ``price_per_person``, ``currency``, ``deposit_required``, ``includes_materials``, ``includes_apron``, ``includes_take_home_box``, ``take_home_pieces``, ``menu``, ``skill_level``, ``language``, ``age_min``, ``kids_allowed``, ``group_size``, ``room``, ``booking_deadline_hours``, ``refund_policy``, ``bookings``, ``photos_count``, ``rating``, ``status``, ``notes``, ``name``, ``phone``, ``seats``, ``paid``.

        Example:
        | ${result}= | Generate Chocolate Workshop |
        """
        shop = shop or self.generate_chocolate_shop()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 3, 5, 7, 14]))
        capacity = random.randint(4, 20)
        booked = random.randint(0, capacity)
        price = round(random.uniform(120, 480), 2)
        return {
            "workshop_id": f"chws_{secrets.token_hex(4)}",
            "workshop_code": f"CWS-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "title": random.choice(["Chocolate Making 101", "Truffle Rolling Masterclass", "Bean to Bar Workshop", "Chocolate & Dates Pairing", "Kids Chocolate Workshop", "Tempering Masterclass", "Chocolate Tasting Class"]),
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "instructor_name": shop.get("head_chocolatier", self._person()),
            "workshop_date": day.isoformat(),
            "start_time": random.choice(["10:00", "11:00", "12:00", "16:00", "17:00", "18:00"]),
            "duration_minutes": random.choice([60, 90, 120, 150, 180]),
            "capacity": capacity,
            "booked_count": booked,
            "available_spots": capacity - booked,
            "waitlist_count": random.randint(0, 4),
            "price_per_person": price,
            "currency": "SAR",
            "deposit_required": random.choice([0.0, round(price * 0.25, 2), round(price * 0.5, 2)]),
            "includes_materials": True,
            "includes_apron": random.choice([True, True, False]),
            "includes_take_home_box": random.choice([True, True, True, False]),
            "take_home_pieces": random.randint(4, 16),
            "menu": random.sample(["Temper dark chocolate", "Make ganache", "Roll truffles", "Mould pralines", "Decorate bars", "Wrap gift box", "Make date chocolate"], k=random.randint(3, 5)),
            "skill_level": random.choice(["Beginner", "Beginner", "All levels", "Intermediate", "Advanced"]),
            "language": random.choice(["English", "Arabic", "Bilingual"]),
            "age_min": random.choice([6, 8, 10, 12, 16, 18]),
            "kids_allowed": random.choice([True, True, False]),
            "group_size": random.randint(2, 6),
            "room": random.choice(["Workshop Studio", "Tasting Room", "Main Kitchen", "Private Room"]),
            "booking_deadline_hours": random.choice([12, 24, 48]),
            "refund_policy": random.choice(["Full refund 48h before", "50% refund 24h before", "Non-refundable", "Rebooking allowed"]),
            "bookings": [{"name": self._person(), "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}", "seats": random.randint(1, 3), "paid": random.choice([True, True, False])} for _ in range(min(3, max(0, booked)))],
            "photos_count": random.randint(0, 15),
            "rating": round(random.uniform(4.0, 5.0), 1) if day < date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["draft", "scheduled", "scheduled", "confirmed", "open", "full", "completed", "cancelled"])),
            "notes": random.choice(["", "Popular weekend class", "Bring an apron", "Kids must be accompanied", "Take-home gift box included", "Valentine's special"]),
        }

    @keyword("Generate Chocolate Subscription")
    def generate_chocolate_subscription(self, shop=None, customer_name=None, plan=None, status=None):
        """Generates a chocolate subscription with plan, frequency, preferences, delivery and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``shop_id``, ``shop_name``, ``customer_name``, ``customer_phone``, ``customer_email``, ``plan``, ``frequency``, ``box_size``, ``price_per_delivery``, ``duration_months``, ``start_date``, ``next_delivery_date``, ``end_date``, ``total_contract_value``, ``currency``, ``chocolate_preferences``, ``excluded_chocolates``, ``preferred_flavors``, ``nut_allergy``, ``sugar_free``, ``gift_subscription``, ``gift_card_message``, ``delivery_included``, ``delivery_city``, ``delivery_address``, ``delivery_day_preference``, ``payment_method``, ``payment_status``, ``boxes_delivered``, ``boxes_remaining``, ``auto_renew``, ``pause_requested``, ``pause_until``, ``cancelled_date``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Chocolate Subscription |
        """
        shop = shop or self.generate_chocolate_shop()
        customer_name = customer_name or self._person()
        plan = plan or random.choice(["Monthly Tasting Box", "Chocolate Club", "Dark Lover Box", "Milk Chocolate Box", "Vegan Box", "Cotton Candy Box", "Gift Subscription", "Corporate Box"])
        frequency = random.choice(["Monthly", "Monthly", "Bi-Weekly", "Quarterly"])
        box_size = random.choice(self.BOX_SIZES)
        price = round(box_size * random.uniform(7, 16), 2)
        duration = random.choice([1, 3, 6, 12])
        start = date.today() - timedelta(days=random.randint(0, 90))
        return {
            "subscription_id": f"chsub_{secrets.token_hex(5)}",
            "subscription_number": f"CSUB-{start.year}-{random.randint(10000, 99999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "customer_email": f"sub_{secrets.token_hex(3)}@example.sa",
            "plan": plan,
            "frequency": frequency,
            "box_size": box_size,
            "price_per_delivery": price,
            "duration_months": duration,
            "start_date": start.isoformat(),
            "next_delivery_date": (date.today() + timedelta(days=random.choice([3, 7, 14, 30]))).isoformat(),
            "end_date": (start + timedelta(days=duration * 30)).isoformat(),
            "total_contract_value": round(price * duration, 2),
            "currency": "SAR",
            "chocolate_preferences": random.sample(self.CHOCOLATE_TYPES, k=random.randint(2, 4)),
            "excluded_chocolates": random.sample(["Nuts", "Sugar-Free", "White Chocolate", "Fruit fillings", "Coffee"], k=random.randint(0, 2)),
            "preferred_flavors": random.sample(self.FLAVORS, k=random.randint(2, 4)),
            "nut_allergy": random.choice([False, False, True]),
            "sugar_free": random.choice([False, False, True]),
            "gift_subscription": random.choice([False, False, True]),
            "gift_card_message": random.choice([None, None, "Happy Birthday!", "Enjoy your chocolates!", "Best wishes"]) if random.choice([True, False]) else None,
            "delivery_included": random.choice([True, True, False]),
            "delivery_city": random.choice(self.CITIES),
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {random.choice(self.DISTRICTS)}",
            "delivery_day_preference": random.choice(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"]),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "pending", "past_due"]),
            "boxes_delivered": random.randint(0, duration),
            "boxes_remaining": random.randint(0, duration),
            "auto_renew": random.choice([True, True, False]),
            "pause_requested": random.choice([False, False, False, True]),
            "pause_until": (date.today() + timedelta(days=random.choice([7, 14, 30]))).isoformat() if random.choice([False, False, False, True]) else None,
            "cancelled_date": None,
            "notes": random.choice(["", "Gift for family member", "Prefers dark chocolate", "No nuts please", "Deliver to office", "Monthly surprise box"]),
            "status": status or random.choice(["active", "active", "active", "paused", "pending", "past_due", "cancelled", "completed", "expired"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 60))),
        }
