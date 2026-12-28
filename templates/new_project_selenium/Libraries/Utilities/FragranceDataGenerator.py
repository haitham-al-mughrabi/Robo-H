import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FragranceDataGenerator:
    """
    Robot Framework library for fragrance/perfume test data: perfumes, samples,
    orders, collections, reviews, inventory and custom perfume orders.

    Examples:
    | ${perfume}= | Generate Perfume | family="Woody" |
    | ${order}= | Generate Fragrance Order | perfume=${perfume} |
    | ${custom}= | Generate Custom Perfume Order | family="Oriental" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FAMILIES = ["Floral", "Woody", "Oriental", "Fresh", "Citrus", "Aquatic", "Gourmand", "Chypre", "Fougere", "Leather", "Musk", "Amber", "Green", "Spicy"]
    CONCENTRATIONS = [("Parfum", 1.0), ("Extrait de Parfum", 0.95), ("Eau de Parfum", 0.75), ("Eau de Toilette", 0.55), ("Eau de Cologne", 0.35), ("Eau Fraiche", 0.2)]
    TOP_NOTES = ["Bergamot", "Lemon", "Grapefruit", "Orange Blossom", "Lavender", "Mint", "Pink Pepper", "Cardamom", "Green Apple", "Saffron", "Cinnamon", "Petitgrain"]
    HEART_NOTES = ["Rose", "Jasmine", "Iris", "Ylang-Ylang", "Geranium", "Lily of the Valley", "Saffron", "Nutmeg", "Clove", "Tuberose", "Peony", "Osmanthus"]
    BASE_NOTES = ["Oud", "Sandalwood", "Cedarwood", "Vetiver", "Patchouli", "Amber", "Musk", "Vanilla", "Tonka Bean", "Benzoin", "Leather", "Oakmoss", "Incense", "Labdanum"]
    SEASONS = ["Spring", "Summer", "Autumn", "Winter", "All Seasons"]
    OCCASIONS = ["Daily", "Evening", "Formal", "Office", "Wedding", "Special Occasion", "Ramadan", "Eid", "Travel", "Signature"]
    GENDERS = ["Men", "Women", "Unisex", "Unisex"]
    BOTTLE_SIZES = [30, 50, 75, 100, 125, 200]
    BRANDS = ["Maison Oud", "Desert Rose Parfums", "Arabian Essence", "Atelier Jeddah", "Riyadh Scents", "Niche House", "Luxury Maison", "Local Artisan"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card", "Bank Transfer"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(FragranceDataGenerator.FIRST_NAMES)} {random.choice(FragranceDataGenerator.LAST_NAMES)}"

    @keyword("Get Fragrance Families")
    def get_fragrance_families(self):
        """Returns supported fragrance families.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fragrance Families |
        """
        return list(self.FAMILIES)

    @keyword("Get Fragrance Concentration Types")
    def get_fragrance_concentration_types(self):
        """Returns supported perfume concentrations with relative strength.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``name``, ``strength``.

        Example:
        | ${values}= | Get Fragrance Concentration Types |
        """
        return [{"name": name, "strength": factor} for name, factor in self.CONCENTRATIONS]

    @keyword("Generate Perfume")
    def generate_perfume(self, name=None, brand=None, family=None, gender=None, concentration=None, price=None):
        """Generates a perfume with notes pyramid, bottle size, longevity, price and stock.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``brand`` (default ``None``): Optional brand override.
        - ``family`` (default ``None``): Optional family value; the default or a generated value is used when omitted.
        - ``gender`` (default ``None``): Optional gender override (``male`` or ``female``).
        - ``concentration`` (default ``None``): Optional concentration value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).

        Returns:
        Dictionary with keys: ``perfume_id``, ``sku``, ``name``, ``brand``, ``gender``, ``family``, ``sub_family``, ``concentration``, ``strength_factor``, ``top_notes``, ``heart_notes``, ``base_notes``, ``bottle_size_ml``, ``bottle_color``, ``cap_style``, ``longevity_hours``, ``sillage``, ``projection``, ``best_season``, ``best_occasion``, ``release_year``, ``perfumer``, ``price``, ``cost``, ``currency``, ``stock_quantity``, ``reorder_level``, ``limited_edition``, ``discontinued``, ``rating``, ``reviews_count``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Perfume |
        """
        family = family or random.choice(self.FAMILIES)
        if family not in self.FAMILIES:
            raise ValueError(f"Unsupported family '{family}'")
        brand = brand or random.choice(self.BRANDS)
        gender = gender or random.choice(self.GENDERS)
        if concentration:
            found = next((c for c in self.CONCENTRATIONS if concentration.lower() in c[0].lower()), None)
            conc_name, strength = found or (concentration, 0.7)
        else:
            conc_name, strength = random.choice(self.CONCENTRATIONS)
        size = random.choice(self.BOTTLE_SIZES)
        perfume_price = round(float(price), 2) if price is not None else round(random.uniform(180, 4500) * (size / 100.0) * (0.7 + strength), 2)
        stock = random.randint(0, 80)
        return {
            "perfume_id": f"prf_{secrets.token_hex(4)}",
            "sku": f"PF-{brand[:3].upper()}-{random.randint(10000, 99999)}",
            "name": name or f"{random.choice(['Oud Royale', 'Desert Rose', 'Amber Night', 'White Musk', 'Royal Saffron', 'Cedar Mist', 'Golden Bakhoor', 'Velvet Jasmine', 'Sahara Wind', 'Midnight Leather'])} {conc_name}",
            "brand": brand,
            "gender": gender,
            "family": family,
            "sub_family": random.choice(["Aromatic", "Floral Woody", "Oriental Spicy", "Woody Amber", "Fresh Citrus", "Gourmand Vanilla", "Aquatic"]),
            "concentration": conc_name,
            "strength_factor": strength,
            "top_notes": random.sample(self.TOP_NOTES, k=random.randint(2, 4)),
            "heart_notes": random.sample(self.HEART_NOTES, k=random.randint(2, 4)),
            "base_notes": random.sample(self.BASE_NOTES, k=random.randint(2, 4)),
            "bottle_size_ml": size,
            "bottle_color": random.choice(["Clear", "Amber", "Black", "Gold", "Rose", "Blue", "Green"]),
            "cap_style": random.choice(["Wooden", "Gold", "Matte Black", "Silver", "Crystal", "Magnetic"]),
            "longevity_hours": round(random.uniform(4, 14) * (0.7 + strength * 0.5), 1),
            "sillage": random.choice(["soft", "moderate", "moderate", "strong", "enormous"]),
            "projection": random.choice(["intimate", "moderate", "strong", "heavy"]),
            "best_season": random.sample(self.SEASONS, k=random.randint(1, 2)),
            "best_occasion": random.sample(self.OCCASIONS, k=random.randint(1, 3)),
            "release_year": random.randint(2015, 2026),
            "perfumer": self._person(),
            "price": perfume_price,
            "cost": round(perfume_price * random.uniform(0.3, 0.55), 2),
            "currency": "SAR",
            "stock_quantity": stock,
            "reorder_level": random.choice([3, 5, 10]),
            "limited_edition": random.choice([False, False, False, True]),
            "discontinued": random.choice([False, False, False, True]),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "reviews_count": random.randint(0, 800),
            "status": "out_of_stock" if stock == 0 else random.choice(["active", "active", "active", "new", "discontinued"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Fragrance Sample")
    def generate_fragrance_sample(self, perfume=None, size_ml=None, stock_quantity=None, status=None):
        """Generates a fragrance sample vial with size, batch, expiry, stock and status.

        Arguments:
        - ``perfume`` (default ``None``): Optional perfume value; the default or a generated value is used when omitted.
        - ``size_ml`` (default ``None``): Optional size ml value; the default or a generated value is used when omitted.
        - ``stock_quantity`` (default ``None``): Optional stock quantity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sample_id``, ``vial_code``, ``perfume_id``, ``perfume_name``, ``brand``, ``family``, ``size_ml``, ``price``, ``currency``, ``stock_quantity``, ``batch_number``, ``filled_date``, ``expiry_date``, ``discovery_set``, ``complimentary_with_order``, ``spray_type``, ``status``.

        Example:
        | ${result}= | Generate Fragrance Sample |
        """
        perfume = perfume or self.generate_perfume()
        size = int(size_ml) if size_ml is not None else random.choice([1, 1.5, 2, 2.5, 3, 5, 10])
        stock = int(stock_quantity) if stock_quantity is not None else random.randint(0, 120)
        sample_price = round(float(perfume.get("price", 500)) * (size / float(perfume.get("bottle_size_ml", 100))) * random.uniform(1.0, 1.6), 2)
        return {
            "sample_id": f"smp_{secrets.token_hex(4)}",
            "vial_code": f"VIAL-{random.randint(10000, 99999)}",
            "perfume_id": perfume.get("perfume_id"),
            "perfume_name": perfume.get("name"),
            "brand": perfume.get("brand"),
            "family": perfume.get("family"),
            "size_ml": size,
            "price": sample_price,
            "currency": "SAR",
            "stock_quantity": stock,
            "batch_number": f"SB-{random.randint(10000, 99999)}",
            "filled_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "expiry_date": (date.today() + timedelta(days=random.randint(90, 900))).isoformat(),
            "discovery_set": random.choice([True, False]),
            "complimentary_with_order": random.choice([False, False, True]),
            "spray_type": random.choice(["Vial", "Atomizer", "Roll-on", "Dabber"]),
            "status": status or ("out_of_stock" if stock == 0 else random.choice(["available", "available", "available", "reserved", "expired"])),
        }

    @keyword("Generate Fragrance Order")
    def generate_fragrance_order(self, customer_name=None, perfumes=None, items_count=None, city=None, status=None):
        """Generates a fragrance order with items, discount, gift wrap, VAT and shipping.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``perfumes`` (default ``None``): Optional perfumes value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``city``, ``delivery_address``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``gift_wrap``, ``gift_wrap_fee``, ``gift_message``, ``complimentary_sample``, ``shipping_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``delivery_method``, ``delivery_date``, ``status``, ``sales_rep``, ``created_at``, ``notes``.

        Example:
        | ${result}= | Generate Fragrance Order |
        """
        if perfumes:
            items_source = list(perfumes)
        else:
            count = int(items_count) if items_count is not None else random.randint(1, 3)
            items_source = [self.generate_perfume() for _ in range(count)]
        lines = []
        subtotal = 0.0
        for perfume in items_source:
            qty = random.randint(1, 2)
            unit = float(perfume.get("price", 500))
            line = round(unit * qty, 2)
            subtotal += line
            lines.append({"perfume_id": perfume.get("perfume_id"), "name": perfume.get("name"), "brand": perfume.get("brand"), "size_ml": perfume.get("bottle_size_ml"), "quantity": qty, "unit_price": unit, "line_total": line})
        subtotal = round(subtotal, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        sample_gift = random.choice([None, "2ml vial", "3ml vial", "Discovery set"])
        gift_wrap = random.choice([True, False])
        gift_wrap_fee = round(random.uniform(20, 60), 2) if gift_wrap else 0.0
        shipping_fee = random.choice([0.0, 0.0, 25.0, 35.0])
        vat = round((subtotal - discount + gift_wrap_fee + shipping_fee) * 0.15, 2)
        now = self._now()
        city = city or random.choice(self.CITIES)
        return {
            "order_id": f"fro_{secrets.token_hex(5)}",
            "order_number": f"FRG-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "delivery_address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "items": lines,
            "items_count": len(lines),
            "subtotal": subtotal,
            "discount": discount,
            "gift_wrap": gift_wrap,
            "gift_wrap_fee": gift_wrap_fee,
            "gift_message": random.choice(["", "Enjoy this scent", "With love", "Happy Birthday", "Congratulations"]) if gift_wrap else "",
            "complimentary_sample": sample_gift,
            "shipping_fee": shipping_fee,
            "vat": vat,
            "total": round(subtotal - discount + gift_wrap_fee + shipping_fee + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending"]),
            "delivery_method": random.choice(["Standard delivery", "Express delivery", "Store pickup", "Same day delivery"]),
            "delivery_date": (now.date() + timedelta(days=random.choice([0, 1, 2, 3, 5]))).isoformat(),
            "status": status or random.choice(["new", "confirmed", "packed", "shipped", "delivered", "delivered", "cancelled", "returned"]),
            "sales_rep": self._person(),
            "created_at": self._iso(now),
            "notes": random.choice(["", "Gift order", "Leave at reception", "Call before delivery", "Include discovery menu"]),
        }

    @keyword("Generate Fragrance Collection")
    def generate_fragrance_collection(self, name=None, brand=None, perfumes_count=None, launch_days_from_now=None, status=None):
        """Generates a fragrance collection with theme, perfumes, pricing and launch date.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``brand`` (default ``None``): Optional brand override.
        - ``perfumes_count`` (default ``None``): Optional number of perfumes items; randomized when omitted.
        - ``launch_days_from_now`` (default ``None``): Optional day offset/value for launch days from now; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``collection_id``, ``collection_code``, ``name``, ``brand``, ``theme``, ``main_family``, ``perfumes``, ``perfumes_count``, ``total_value``, ``set_price``, ``currency``, ``launch_date``, ``days_until_launch``, ``limited_edition``, ``edition_size``, ``packaging``, ``includes_samples``, ``perfumer``, ``status``, ``created_at``, ``perfume_id``, ``family``, ``bottle_size_ml``, ``price``.

        Example:
        | ${result}= | Generate Fragrance Collection |
        """
        brand = brand or random.choice(self.BRANDS)
        family = random.choice(self.FAMILIES)
        count = int(perfumes_count) if perfumes_count is not None else random.randint(2, 6)
        perfumes = [self.generate_perfume(brand=brand, family=random.choice([family, family, random.choice(self.FAMILIES)])) for _ in range(count)]
        total_value = round(sum(float(p.get("price", 500)) for p in perfumes), 2)
        launch = date.today() + timedelta(days=int(launch_days_from_now) if launch_days_from_now is not None else random.choice([-30, 0, 7, 14, 30, 60]))
        return {
            "collection_id": f"fcl_{secrets.token_hex(4)}",
            "collection_code": f"COL-{random.randint(1000, 9999)}",
            "name": name or f"{brand} {random.choice(['Desert', 'Royal', 'Golden', 'Noir', 'Lumière', 'Heritage', 'Oud', 'Bloom'])} Collection",
            "brand": brand,
            "theme": random.choice(["Desert Oasis", "Arabian Nights", "Floral Garden", "Winter Woods", "Royal Gold", "Mediterranean Summer", "Midnight"]),
            "main_family": family,
            "perfumes": [{"perfume_id": p.get("perfume_id"), "name": p.get("name"), "family": p.get("family"), "bottle_size_ml": p.get("bottle_size_ml"), "price": p.get("price")} for p in perfumes],
            "perfumes_count": len(perfumes),
            "total_value": total_value,
            "set_price": round(total_value * random.uniform(0.75, 0.95), 2),
            "currency": "SAR",
            "launch_date": launch.isoformat(),
            "days_until_launch": (launch - date.today()).days,
            "limited_edition": random.choice([True, False]),
            "edition_size": random.choice([None, 250, 500, 1000, 2000]),
            "packaging": random.choice(["Luxury box", "Velvet pouch", "Wooden chest", "Gift set", "Collector's case"]),
            "includes_samples": random.choice([True, True, False]),
            "perfumer": self._person(),
            "status": status or random.choice(["announced", "preorder", "available", "available", "limited", "sold_out", "archived"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 120))),
        }

    @keyword("Generate Fragrance Review")
    def generate_fragrance_review(self, perfume=None, customer_name=None, rating=None):
        """Generates a fragrance review with longevity, sillage, scent and value ratings.

        Arguments:
        - ``perfume`` (default ``None``): Optional perfume value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``rating`` (default ``None``): Optional review/test rating override.

        Returns:
        Dictionary with keys: ``review_id``, ``perfume_id``, ``perfume_name``, ``brand``, ``customer_name``, ``rating``, ``scent_rating``, ``longevity_rating``, ``sillage_rating``, ``value_rating``, ``headline``, ``comment``, ``skin_type``, ``climate``, ``batch_year``, ``recommended``, ``verified_purchase``, ``helpful_count``, ``created_at``, ``status``, ``response_from_brand``.

        Example:
        | ${result}= | Generate Fragrance Review |
        """
        perfume = perfume or self.generate_perfume()
        rating = int(rating) if rating is not None else random.choice([2, 3, 4, 4, 5, 5, 5])
        comments = {
            1: ["Did not last and smelled synthetic.", "Strong alcohol opening and headache-inducing."],
            2: ["Nice opening but disappears fast.", "Not worth the price for me."],
            3: ["Pleasant everyday scent.", "Good but projection is moderate."],
            4: ["Beautiful and long lasting!", "Gets compliments every time.", "Great for evenings."],
            5: ["Masterpiece! Signature scent material.", "Amazing longevity and beautiful dry down!", "Best purchase this year!"],
        }
        return {
            "review_id": f"frv_{secrets.token_hex(4)}",
            "perfume_id": perfume.get("perfume_id"),
            "perfume_name": perfume.get("name"),
            "brand": perfume.get("brand"),
            "customer_name": customer_name or self._person(),
            "rating": rating,
            "scent_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "longevity_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "sillage_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "value_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "headline": random.choice(["Love it", "Good but overpriced", "Signature worthy", "Would not rebuy", "Amazing dry down"]),
            "comment": random.choice(comments.get(rating, comments[4])),
            "skin_type": random.choice(["dry", "normal", "oily", "combination"]),
            "climate": random.choice(["hot", "humid", "dry heat", "cool", "cold"]),
            "batch_year": random.randint(2019, 2026),
            "recommended": rating >= 4,
            "verified_purchase": random.choice([True, True, False]),
            "helpful_count": random.randint(0, 250),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 60))),
            "status": random.choice(["published", "published", "pending_moderation", "hidden"]),
            "response_from_brand": random.choice([None, None, "Thank you for your review!", "We appreciate your feedback."]),
        }

    @keyword("Generate Fragrance Inventory Record")
    def generate_fragrance_inventory_record(self, perfume=None, warehouse=None, city=None):
        """Generates a fragrance inventory record with batch, quantity, testers and expiry.

        Arguments:
        - ``perfume`` (default ``None``): Optional perfume value; the default or a generated value is used when omitted.
        - ``warehouse`` (default ``None``): Optional warehouse value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``inventory_id``, ``perfume_id``, ``sku``, ``perfume_name``, ``brand``, ``warehouse``, ``city``, ``location``, ``batch_number``, ``quantity_on_hand``, ``reserved_quantity``, ``available_quantity``, ``tester_quantity``, ``damaged_quantity``, ``reorder_level``, ``reorder_needed``, ``unit_cost``, ``total_value``, ``currency``, ``batch_expiry_date``, ``last_count_date``, ``status``.

        Example:
        | ${result}= | Generate Fragrance Inventory Record |
        """
        perfume = perfume or self.generate_perfume()
        city = city or random.choice(self.CITIES)
        qty = random.randint(0, 100)
        reserved = min(qty, random.randint(0, max(1, qty // 5))) if qty else 0
        return {
            "inventory_id": f"finv_{secrets.token_hex(4)}",
            "perfume_id": perfume.get("perfume_id"),
            "sku": perfume.get("sku"),
            "perfume_name": perfume.get("name"),
            "brand": perfume.get("brand"),
            "warehouse": warehouse or f"{city} Main Warehouse",
            "city": city,
            "location": f"Aisle {random.choice(['A', 'B', 'C'])}-Shelf {random.randint(1, 20)}-Bin {random.randint(1, 9)}",
            "batch_number": f"PB-{random.randint(10000, 99999)}",
            "quantity_on_hand": qty,
            "reserved_quantity": reserved,
            "available_quantity": qty - reserved,
            "tester_quantity": random.randint(0, 6),
            "damaged_quantity": random.randint(0, max(0, qty // 25)),
            "reorder_level": random.choice([5, 10, 15]),
            "reorder_needed": qty - reserved <= 5,
            "unit_cost": perfume.get("cost", 150),
            "total_value": round(qty * float(perfume.get("cost", 150)), 2),
            "currency": "SAR",
            "batch_expiry_date": (date.today() + timedelta(days=random.randint(30, 900))).isoformat(),
            "last_count_date": (date.today() - timedelta(days=random.randint(0, 60))).isoformat(),
            "status": "out_of_stock" if qty == 0 else random.choice(["in_stock", "in_stock", "in_stock", "low_stock", "quarantined", "expired"]),
        }

    @keyword("Generate Custom Perfume Order")
    def generate_custom_perfume_order(self, customer_name=None, family=None, bottle_size_ml=None, status=None):
        """Generates a bespoke/custom perfume order with notes, brief, price and completion date.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``family`` (default ``None``): Optional family value; the default or a generated value is used when omitted.
        - ``bottle_size_ml`` (default ``None``): Optional bottle size ml value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``custom_order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``family``, ``brief``, ``top_notes``, ``heart_notes``, ``base_notes``, ``concentration``, ``strength_factor``, ``bottle_size_ml``, ``bottle_design``, ``engraving_text``, ``gender``, ``intensity``, ``price``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_status``, ``perfumer``, ``order_date``, ``estimated_completion_date``, ``days_until_completion``, ``consultation_done``, ``trial_sample_rounds``, ``final_approval``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Custom Perfume Order |
        """
        customer_name = customer_name or self._person()
        family = family or random.choice(self.FAMILIES)
        if family not in self.FAMILIES:
            family = random.choice(self.FAMILIES)
        size = int(bottle_size_ml) if bottle_size_ml is not None else random.choice([30, 50, 100])
        conc_name, strength = random.choice(self.CONCENTRATIONS[:4])
        price = round(random.uniform(1200, 6500) * (size / 50.0), 2)
        deposit = round(price * 0.5, 2)
        ordered = date.today() - timedelta(days=random.randint(0, 10))
        completion = ordered + timedelta(days=random.randint(7, 30))
        return {
            "custom_order_id": f"fcus_{secrets.token_hex(5)}",
            "order_number": f"CUST-{ordered.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "family": family,
            "brief": random.choice(["Fresh everyday scent", "Strong evening oud", "Floral wedding perfume", "Gift for spouse", "Signature office scent", "Inspired by desert rain"]),
            "top_notes": random.sample(self.TOP_NOTES, k=random.randint(1, 3)),
            "heart_notes": random.sample(self.HEART_NOTES, k=random.randint(1, 3)),
            "base_notes": random.sample(self.BASE_NOTES, k=random.randint(1, 3)),
            "concentration": conc_name,
            "strength_factor": strength,
            "bottle_size_ml": size,
            "bottle_design": random.choice(["Classic glass", "Gold cap", "Wooden cap", "Engraved bottle", "Crystal bottle", "Matte black"]),
            "engraving_text": random.choice(["", "", "With love", customer_name.split()[0], "2026", "Signature"]),
            "gender": random.choice(self.GENDERS),
            "intensity": random.choice(["Light", "Moderate", "Strong", "Extra Strong"]),
            "price": price,
            "deposit_paid": deposit,
            "balance_due": round(price - deposit, 2),
            "currency": "SAR",
            "payment_status": random.choice(["deposit_paid", "deposit_paid", "paid_full", "pending"]),
            "perfumer": self._person(),
            "order_date": ordered.isoformat(),
            "estimated_completion_date": completion.isoformat(),
            "days_until_completion": (completion - date.today()).days,
            "consultation_done": random.choice([True, True, False]),
            "trial_sample_rounds": random.randint(0, 3),
            "final_approval": random.choice([True, False, None]),
            "status": status or random.choice(["consultation", "formulation", "trial", "approved", "bottling", "ready", "completed", "cancelled"]),
            "notes": random.choice(["", "Sensitive to strong musk", "Prefers lighter projection", "Gift packaging required", "Reuse previous formula"]),
        }
