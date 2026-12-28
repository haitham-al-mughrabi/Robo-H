import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FashionDataGenerator:
    """
    Robot Framework library for fashion/apparel test data: garments, size
    charts, colorways, collections, materials and lookbooks.

    Examples:
    | ${garment}= | Generate Garment |
    | ${size_chart}= | Generate Size Chart | garment=${garment} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Tops", "Bottoms", "Dresses", "Outerwear", "Footwear", "Accessories", "Activewear", "Abayas", "Shemagh & Ghutra"]
    GARMENT_TYPES = ["T-Shirt", "Shirt", "Hoodie", "Jeans", "Dress", "Jacket", "Sneakers", "Abaya", "Scarf", "Watch"]
    SIZES = ["XS", "S", "M", "L", "XL", "XXL", "36", "38", "40", "42", "44"]
    COLORS = ["Black", "White", "Navy", "Beige", "Olive", "Red", "Burgundy", "Grey", "Cream", "Blue"]
    MATERIALS = ["Cotton", "Linen", "Polyester", "Wool", "Silk", "Denim", "Leather", "Nylon", "Viscose", "Cashmere"]
    PATTERNS = ["Solid", "Striped", "Checked", "Floral", "Geometric", "Embroidered", "Textured"]
    GENDERS = ["Men", "Women", "Unisex", "Kids"]
    SEASONS = ["Spring", "Summer", "Fall", "Winter", "All-Season"]
    COLLECTION_STATUSES = ["planned", "in_production", "available", "available", "sold_out", "archived"]
    BRANDS = ["Al Noor Studio", "Desert Threads", "Riyadh Atelier", "Gulf Wear", "Modern Abaya", "Urban Souq"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Fashion Categories")
    def get_fashion_categories(self):
        """Returns supported fashion categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fashion Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Sizes")
    def get_sizes(self):
        """Returns supported garment sizes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Sizes |
        """
        return list(self.SIZES)

    @keyword("Generate Garment")
    def generate_garment(self, name=None, category=None, gender=None, season=None):
        """Generates a garment/product record with material and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``gender`` (default ``None``): Optional gender override (``male`` or ``female``).
        - ``season`` (default ``None``): Optional season value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``garment_id``, ``sku``, ``name``, ``brand``, ``category``, ``garment_type``, ``gender``, ``season``, ``collection``, ``color``, ``pattern``, ``material``, ``material_composition``, ``care_instructions``, ``cost``, ``price``, ``currency``, ``is_new``, ``status``, ``created_at``, ``percent``.

        Example:
        | ${result}= | Generate Garment |
        """
        category = category or random.choice(self.CATEGORIES)
        if category not in self.CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        garment_type = random.choice(self.GARMENT_TYPES)
        brand = random.choice(self.BRANDS)
        cost = round(random.uniform(30, 600), 2)
        price = round(cost * random.uniform(1.8, 3.5), 2)
        return {
            "garment_id": f"gr_{secrets.token_hex(4)}",
            "sku": f"FAS-{category[:3].upper()}-{random.randint(10000, 99999)}",
            "name": name or f"{brand} {random.choice(self.MATERIALS)} {garment_type}",
            "brand": brand,
            "category": category,
            "garment_type": garment_type,
            "gender": gender or random.choice(self.GENDERS),
            "season": season or random.choice(self.SEASONS),
            "collection": random.choice(["Spring 2026", "Summer 2026", "Fall 2025", "Ramadan 2026", "Essentials 2026"]),
            "color": random.choice(self.COLORS),
            "pattern": random.choice(self.PATTERNS),
            "material": random.choice(self.MATERIALS),
            "material_composition": [
                {"material": random.choice(self.MATERIALS), "percent": random.choice([100, 95, 80, 70, 60, 50])}
            ],
            "care_instructions": random.choice(["Machine wash cold", "Hand wash only", "Dry clean only", "Do not bleach", "Iron low heat"]),
            "cost": cost,
            "price": price,
            "currency": "SAR",
            "is_new": random.choice([True, False]),
            "status": random.choice(["active", "active", "active", "draft", "discontinued"]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Size Chart")
    def generate_size_chart(self, garment=None, size_count=None):
        """Generates a garment size chart with body measurements.

        Arguments:
        - ``garment`` (default ``None``): Optional garment value; the default or a generated value is used when omitted.
        - ``size_count`` (default ``None``): Optional number of size items; randomized when omitted.

        Returns:
        Dictionary with keys: ``size_chart_id``, ``garment_id``, ``garment_name``, ``gender``, ``sizes``, ``size_count``, ``fit``, ``measurement_unit``.

        Example:
        | ${result}= | Generate Size Chart |
        """
        garment = garment or self.generate_garment()
        count = int(size_count) if size_count is not None else random.randint(4, 7)
        sizes = random.sample(self.SIZES, k=min(count, len(self.SIZES)))
        entries = []
        for size in sizes:
            entries.append(
                {
                    "size": size,
                    "chest_cm": random.randint(80, 130),
                    "waist_cm": random.randint(60, 120),
                    "hip_cm": random.randint(85, 140),
                    "length_cm": random.randint(55, 110),
                    "sleeve_cm": random.randint(50, 75),
                    "weight_range_kg": f"{random.randint(45, 75)}-{random.randint(76, 120)}",
                }
            )
        return {
            "size_chart_id": f"szc_{secrets.token_hex(4)}",
            "garment_id": garment.get("garment_id"),
            "garment_name": garment.get("name"),
            "gender": garment.get("gender"),
            "sizes": entries,
            "size_count": len(entries),
            "fit": random.choice(["Slim", "Regular", "Relaxed", "Oversized"]),
            "measurement_unit": "cm",
        }

    @keyword("Generate Colorway")
    def generate_colorway(self, garment=None, color=None):
        """Generates a garment colorway/color variant.

        Arguments:
        - ``garment`` (default ``None``): Optional garment value; the default or a generated value is used when omitted.
        - ``color`` (default ``None``): Optional color value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``colorway_id``, ``garment_id``, ``color``, ``hex_code``, ``sku_suffix``, ``available_sizes``, ``stock_quantity``, ``images``, ``status``.

        Example:
        | ${result}= | Generate Colorway |
        """
        garment = garment or self.generate_garment()
        color = color or random.choice(self.COLORS)
        return {
            "colorway_id": f"clw_{secrets.token_hex(4)}",
            "garment_id": garment.get("garment_id"),
            "color": color,
            "hex_code": f"#{secrets.token_hex(3).upper()}",
            "sku_suffix": str(color[:2]).lower(),
            "available_sizes": random.sample(self.SIZES, k=random.randint(2, 6)),
            "stock_quantity": random.randint(0, 500),
            "images": [f"https://cdn.fashion.example.com/{secrets.token_hex(4)}.jpg" for _ in range(random.randint(1, 4))],
            "status": random.choice(["available", "available", "available", "low_stock", "out_of_stock"]),
        }

    @keyword("Generate Fabric Composition")
    def generate_fabric_composition(self, material=None):
        """Generates a fabric/material composition breakdown summing to 100%.

        Arguments:
        - ``material`` (default ``None``): Optional recyclable material override.

        Returns:
        Dictionary with keys: ``material``, ``percent``.

        Example:
        | ${result}= | Generate Fabric Composition |
        """
        primary = material or random.choice(self.MATERIALS)
        others = [m for m in self.MATERIALS if m != primary]
        if random.random() < 0.5:
            return [
                {"material": primary, "percent": 100.0},
            ]
        secondary = random.choice(others)
        primary_percent = random.choice([60, 65, 70, 75, 80, 85, 90])
        return [
            {"material": primary, "percent": float(primary_percent)},
            {"material": secondary, "percent": float(100 - primary_percent)},
        ]

    @keyword("Generate Collection")
    def generate_collection(self, name=None, season=None, garment_count=None):
        """Generates a fashion collection with products and launch dates.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``season`` (default ``None``): Optional season value; the default or a generated value is used when omitted.
        - ``garment_count`` (default ``None``): Optional number of garment items; randomized when omitted.

        Returns:
        Dictionary with keys: ``collection_id``, ``name``, ``season``, ``brand``, ``garment_count``, ``launch_date``, ``end_date``, ``status``, ``theme``, ``lookbook_url``.

        Example:
        | ${result}= | Generate Collection |
        """
        season = season or random.choice(self.SEASONS)
        count = int(garment_count) if garment_count is not None else random.randint(5, 30)
        launch = date.today() + timedelta(days=random.randint(-60, 90))
        return {
            "collection_id": f"col_{secrets.token_hex(4)}",
            "name": name or f"{season} {random.choice(['Elegance', 'Everyday', 'Heritage', 'Desert', 'Modern'])} Collection",
            "season": season,
            "brand": random.choice(self.BRANDS),
            "garment_count": count,
            "launch_date": launch.isoformat(),
            "end_date": (launch + timedelta(days=random.randint(60, 180))).isoformat(),
            "status": random.choice(self.COLLECTION_STATUSES),
            "theme": random.choice(["Minimalist", "Bold", "Traditional", "Streetwear", "Modest Fashion", "Sustainable"]),
            "lookbook_url": f"https://cdn.fashion.example.com/lookbooks/{secrets.token_hex(4)}.pdf",
        }

    @keyword("Generate Lookbook")
    def generate_lookbook(self, collection=None, look_count=None):
        """Generates a lookbook with styling looks.

        Arguments:
        - ``collection`` (default ``None``): Optional collection value; the default or a generated value is used when omitted.
        - ``look_count`` (default ``None``): Optional number of look items; randomized when omitted.

        Returns:
        Dictionary with keys: ``lookbook_id``, ``collection_id``, ``collection_name``, ``looks``, ``look_count``, ``published_at``, ``status``.

        Example:
        | ${result}= | Generate Lookbook |
        """
        collection = collection or self.generate_collection()
        count = int(look_count) if look_count is not None else random.randint(3, 10)
        looks = []
        for index in range(count):
            looks.append(
                {
                    "look_number": index + 1,
                    "title": random.choice(["Desert Sunset", "City Minimal", "Modern Heritage", "Weekend Casual", "Evening Elegance", "Ramadan Nights"]),
                    "garment_ids": [f"gr_{secrets.token_hex(3)}" for _ in range(random.randint(1, 4))],
                    "model": random.choice(["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla"]),
                    "photographer": random.choice(["Studio A", "Studio B", "Freelance"]),
                    "image_url": f"https://cdn.fashion.example.com/looks/{secrets.token_hex(4)}.jpg",
                }
            )
        return {
            "lookbook_id": f"lbk_{secrets.token_hex(4)}",
            "collection_id": collection.get("collection_id"),
            "collection_name": collection.get("name"),
            "looks": looks,
            "look_count": count,
            "published_at": self._iso(self._now()),
            "status": random.choice(["draft", "published", "published", "archived"]),
        }

    @keyword("Generate Fashion Order")
    def generate_fashion_order(self, garment=None, size=None, quantity=None):
        """Generates a garment order line with price and tax.

        Arguments:
        - ``garment`` (default ``None``): Optional garment value; the default or a generated value is used when omitted.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.

        Returns:
        Dictionary with keys: ``order_line_id``, ``garment_id``, ``garment_name``, ``size``, ``color``, ``quantity``, ``unit_price``, ``subtotal``, ``vat_amount``, ``total``, ``currency``, ``fulfillment``, ``status``, ``ordered_at``.

        Example:
        | ${result}= | Generate Fashion Order |
        """
        garment = garment or self.generate_garment()
        size = size or random.choice(self.SIZES)
        quantity = int(quantity) if quantity is not None else random.randint(1, 4)
        unit_price = float(garment.get("price", 300.0))
        subtotal = round(unit_price * quantity, 2)
        vat = round(subtotal * 0.15, 2)
        return {
            "order_line_id": f"for_{secrets.token_hex(5)}",
            "garment_id": garment.get("garment_id"),
            "garment_name": garment.get("name"),
            "size": size,
            "color": garment.get("color"),
            "quantity": quantity,
            "unit_price": unit_price,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "currency": garment.get("currency", "SAR"),
            "fulfillment": random.choice(["ship_from_store", "ship_from_warehouse", "click_and_collect", "return_in_store"]),
            "status": random.choice(["pending", "packed", "shipped", "delivered", "returned", "cancelled"]),
            "ordered_at": self._iso(self._now()),
        }
