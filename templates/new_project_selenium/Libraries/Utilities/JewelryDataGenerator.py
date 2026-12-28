import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class JewelryDataGenerator:
    """
    Robot Framework library for jewelry test data: products, gemstones, gold
    prices, appraisals, repair orders and sales orders.

    Examples:
    | ${product}= | Generate Jewelry Product | category="Ring" |
    | ${order}= | Generate Jewelry Repair Order | product=${product} |
    | ${appraisal}= | Generate Jewelry Appraisal | product=${product} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Ring", "Necklace", "Bracelet", "Earrings", "Pendant", "Chain", "Watch", "Anklet", "Brooch", "Cufflinks"]
    METALS = ["Yellow Gold", "White Gold", "Rose Gold", "Platinum", "Sterling Silver", "Palladium", "Titanium"]
    KARATS = ["18K", "21K", "22K", "24K", "14K", "925 Silver", "950 Platinum"]
    GEMSTONES = ["Diamond", "Ruby", "Emerald", "Sapphire", "Pearl", "Amethyst", "Topaz", "Opal", "Turquoise", "Aquamarine", "None"]
    CUTS = ["Round Brilliant", "Princess", "Emerald", "Oval", "Cushion", "Pear", "Marquise", "Radiant", "Baguette"]
    CLARITIES = ["FL", "IF", "VVS1", "VVS2", "VS1", "VS2", "SI1", "SI2", "I1"]
    COLORS = ["D", "E", "F", "G", "H", "I", "J"]
    STYLES = ["Solitaire", "Halo", "Vintage", "Modern", "Eternity", "Pave", "Cluster", "Tennis", "Twist"]
    REPAIR_TYPES = ["Ring Resizing", "Chain Soldering", "Stone Tightening", "Rhodium Plating", "Polishing", "Prong Retipping", "Clasp Replacement", "Engraving"]
    ORDER_STATUSES = ["pending", "confirmed", "in_production", "ready", "delivered", "cancelled"]
    APPRASIAL_PURPOSES = ["Insurance", "Resale", "Estate", "Inheritance", "Authentication", "Purchase"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _gold_rate_24k():
        return round(random.uniform(295.0, 345.0), 2)

    @keyword("Get Jewelry Categories")
    def get_jewelry_categories(self):
        """Returns supported jewelry categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Jewelry Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Gemstone Types")
    def get_gemstone_types(self):
        """Returns supported gemstone types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Gemstone Types |
        """
        return list(self.GEMSTONES)

    @keyword("Generate Jewelry Product")
    def generate_jewelry_product(self, name=None, category=None, metal=None, gemstone=None, price=None):
        """Generates a jewelry product with metal, karat, gemstone specs and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``metal`` (default ``None``): Optional metal value; the default or a generated value is used when omitted.
        - ``gemstone`` (default ``None``): Optional gemstone value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``name``, ``category``, ``style``, ``metal``, ``karat``, ``weight_g``, ``gemstone``, ``gemstone_count``, ``gemstone_carat``, ``cut``, ``clarity``, ``color_grade``, ``ring_size``, ``chain_length_cm``, ``metal_cost``, ``gemstone_cost``, ``crafting_cost``, ``cost``, ``price``, ``currency``, ``stock_quantity``, ``certificate_included``, ``warranty_months``, ``hallmark``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Jewelry Product |
        """
        category = category or random.choice(self.CATEGORIES)
        if category not in self.CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        metal = metal or random.choice(self.METALS)
        gemstone = gemstone or random.choice(self.GEMSTONES)
        karat = random.choice(self.KARATS)
        weight_g = round(random.uniform(1.5, 65.0), 2)
        gold_rate = self._gold_rate_24k()
        purity = {"24K": 1.0, "22K": 0.916, "21K": 0.875, "18K": 0.75, "14K": 0.585}.get(karat, 0.925 if "Silver" in karat or "Silver" in metal else 0.95)
        metal_cost = round(weight_g * gold_rate * purity * (0.22 if "Silver" in metal else 1.0), 2)
        stone_cost = 0.0 if gemstone == "None" else round(random.uniform(80, 45000), 2)
        crafting = round(metal_cost * random.uniform(0.15, 0.45) + random.uniform(30, 800), 2)
        total_cost = round(metal_cost + stone_cost + crafting, 2)
        selling = round(float(price), 2) if price is not None else round(total_cost * random.uniform(1.35, 2.2), 2)
        carat = round(random.uniform(0.1, 5.0), 2) if gemstone != "None" else 0.0
        return {
            "product_id": f"jwl_{secrets.token_hex(4)}",
            "sku": f"JW-{category[:3].upper()}-{random.randint(10000, 99999)}",
            "name": name or f"{random.choice(self.STYLES)} {gemstone if gemstone != 'None' else metal} {category}",
            "category": category,
            "style": random.choice(self.STYLES),
            "metal": metal,
            "karat": karat,
            "weight_g": weight_g,
            "gemstone": gemstone,
            "gemstone_count": random.randint(0, 24) if gemstone != "None" else 0,
            "gemstone_carat": carat,
            "cut": random.choice(self.CUTS) if gemstone == "Diamond" else None,
            "clarity": random.choice(self.CLARITIES) if gemstone == "Diamond" else None,
            "color_grade": random.choice(self.COLORS) if gemstone == "Diamond" else None,
            "ring_size": random.randint(5, 13) if category == "Ring" else None,
            "chain_length_cm": random.choice([40, 42, 45, 50, 55, 60]) if category in ("Necklace", "Chain", "Pendant") else None,
            "metal_cost": metal_cost,
            "gemstone_cost": stone_cost,
            "crafting_cost": crafting,
            "cost": total_cost,
            "price": selling,
            "currency": "SAR",
            "stock_quantity": random.choice([0, 1, 1, 2, 3, 5, 10]),
            "certificate_included": random.choice([True, True, False]),
            "warranty_months": random.choice([6, 12, 24, 36]),
            "hallmark": f"{random.choice(['SA', 'GCC', '750', '875', '925'])}-{random.randint(1000, 9999)}",
            "status": random.choice(["active", "active", "active", "draft", "sold_out", "discontinued"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 400))),
        }

    @keyword("Generate Gold Price Quote")
    def generate_gold_price_quote(self, karat="24K", weight_g=None, making_charge_percent=None, include_vat=True):
        """Generates a live-style gold price quote for a given karat and weight.

        Arguments:
        - ``karat`` (default ``'24K'``): Optional karat value; the default or a generated value is used when omitted.
        - ``weight_g`` (default ``None``): Optional weight g value; the default or a generated value is used when omitted.
        - ``making_charge_percent`` (default ``None``): Optional making charge percent value; the default or a generated value is used when omitted.
        - ``include_vat`` (default ``True``): Boolean flag controlling include vat.

        Returns:
        Dictionary with keys: ``quote_id``, ``karat``, ``purity``, ``global_ounce_usd``, ``rate_per_gram_24k``, ``rate_per_gram``, ``weight_g``, ``metal_value``, ``making_charge_percent``, ``making_charge``, ``subtotal``, ``vat``, ``total``, ``currency``, ``quoted_at``, ``valid_minutes``, ``source``.

        Example:
        | ${result}= | Generate Gold Price Quote |
        """
        purity_map = {"24K": 1.0, "22K": 0.9167, "21K": 0.875, "18K": 0.75, "14K": 0.585, "12K": 0.5}
        karat = str(karat).upper()
        if karat not in purity_map:
            raise ValueError(f"Unsupported karat '{karat}'")
        base_rate = self._gold_rate_24k()
        gram_rate = round(base_rate * purity_map[karat], 2)
        weight = round(float(weight_g), 2) if weight_g is not None else round(random.uniform(1, 100), 2)
        metal_value = round(gram_rate * weight, 2)
        making_percent = float(making_charge_percent) if making_charge_percent is not None else random.choice([8, 10, 12, 15, 18, 20])
        making_charge = round(metal_value * making_percent / 100.0, 2)
        subtotal = round(metal_value + making_charge, 2)
        vat = round(subtotal * 0.15, 2) if include_vat else 0.0
        return {
            "quote_id": f"gq_{secrets.token_hex(4)}",
            "karat": karat,
            "purity": purity_map[karat],
            "global_ounce_usd": round(base_rate * 31.1035, 2),
            "rate_per_gram_24k": base_rate,
            "rate_per_gram": gram_rate,
            "weight_g": weight,
            "metal_value": metal_value,
            "making_charge_percent": making_percent,
            "making_charge": making_charge,
            "subtotal": subtotal,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "quoted_at": self._iso(self._now()),
            "valid_minutes": random.choice([5, 10, 15, 30]),
            "source": "Saudi Gold Market (simulated)",
        }

    @keyword("Generate Gemstone")
    def generate_gemstone_record(self, gem_type=None, carat=None, origin=None):
        """Generates a gemstone certificate record with grading and valuation.

        Arguments:
        - ``gem_type`` (default ``None``): Optional gem type override; a realistic value is chosen when omitted.
        - ``carat`` (default ``None``): Optional carat value; the default or a generated value is used when omitted.
        - ``origin`` (default ``None``): Optional origin value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``gemstone_id``, ``certificate_number``, ``gem_type``, ``carat``, ``shape``, ``color``, ``clarity``, ``cut_grade``, ``origin``, ``treatment``, ``price_per_carat``, ``total_value``, ``currency``, ``certifying_lab``, ``certificate_date``, ``verified``.

        Example:
        | ${result}= | Generate Gemstone |
        """
        gem_type = gem_type or random.choice([g for g in self.GEMSTONES if g != "None"])
        if gem_type not in self.GEMSTONES:
            raise ValueError(f"Unsupported gemstone '{gem_type}'")
        carat_value = round(float(carat), 2) if carat is not None else round(random.uniform(0.25, 6.0), 2)
        price_per_carat = round(random.uniform(150, 18000) * (1.2 if gem_type in ("Diamond", "Ruby", "Emerald", "Sapphire") else 0.5), 2)
        return {
            "gemstone_id": f"gem_{secrets.token_hex(4)}",
            "certificate_number": f"GIA-{random.randint(1000000000, 9999999999)}",
            "gem_type": gem_type,
            "carat": carat_value,
            "shape": random.choice(self.CUTS),
            "color": random.choice(self.COLORS) if gem_type == "Diamond" else random.choice(["Red", "Blue", "Green", "Yellow", "Pink", "Purple", "White", "Colorless"]),
            "clarity": random.choice(self.CLARITIES) if gem_type == "Diamond" else random.choice(["Eye Clean", "Slightly Included", "Included", "Translucent"]),
            "cut_grade": random.choice(["Excellent", "Very Good", "Good", "Fair"]) if gem_type == "Diamond" else "N/A",
            "origin": origin or random.choice(["South Africa", "Botswana", "Sri Lanka", "Myanmar", "Colombia", "Brazil", "Madagascar", "Russia", "Unknown"]),
            "treatment": random.choice(["None", "Heat treated", "Oiled", "Irradiated", "Fracture filled"]),
            "price_per_carat": price_per_carat,
            "total_value": round(carat_value * price_per_carat, 2),
            "currency": "SAR",
            "certifying_lab": random.choice(["GIA", "IGI", "HRD", "SSEF", "Gubelin"]),
            "certificate_date": (date.today() - timedelta(days=random.randint(1, 365))).isoformat(),
            "verified": random.choice([True, True, False]),
        }

    @keyword("Generate Jewelry Appraisal")
    def generate_jewelry_appraisal(self, product=None, purpose=None, appraiser_name=None):
        """Generates a jewelry appraisal with replacement value and valuation details.

        Arguments:
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``purpose`` (default ``None``): Optional purpose value; the default or a generated value is used when omitted.
        - ``appraiser_name`` (default ``None``): Optional appraiser name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``appraisal_id``, ``appraisal_number``, ``product_id``, ``product_name``, ``category``, ``metal``, ``karat``, ``gemstone``, ``weight_g``, ``purpose``, ``appraiser_name``, ``appraiser_license``, ``appraisal_date``, ``market_value``, ``replacement_value``, ``liquidation_value``, ``currency``, ``condition_grade``, ``authenticity_confirmed``, ``certificate_attached``, ``remarks``, ``valid_until``.

        Example:
        | ${result}= | Generate Jewelry Appraisal |
        """
        product = product or self.generate_jewelry_product()
        purpose = purpose or random.choice(self.APPRASIAL_PURPOSES)
        retail = round(float(product.get("price", 2500)) * random.uniform(1.05, 1.4), 2)
        replacement = round(retail * random.uniform(1.1, 1.35), 2)
        return {
            "appraisal_id": f"apr_{secrets.token_hex(4)}",
            "appraisal_number": f"AP-{random.randint(100000, 999999)}",
            "product_id": product.get("product_id"),
            "product_name": product.get("name"),
            "category": product.get("category"),
            "metal": product.get("metal"),
            "karat": product.get("karat"),
            "gemstone": product.get("gemstone"),
            "weight_g": product.get("weight_g"),
            "purpose": purpose,
            "appraiser_name": appraiser_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "appraiser_license": f"APP-{random.randint(10000, 99999)}",
            "appraisal_date": date.today().isoformat(),
            "market_value": round(float(product.get("price", 2500)), 2),
            "replacement_value": replacement,
            "liquidation_value": round(retail * 0.55, 2),
            "currency": "SAR",
            "condition_grade": random.choice(["Excellent", "Very Good", "Good", "Fair"]),
            "authenticity_confirmed": random.choice([True, True, True, False]),
            "certificate_attached": product.get("certificate_included", False),
            "remarks": random.choice(["", "Stone tested natural", "No repairs visible", "Minor wear on band", "Hallmark verified"]),
            "valid_until": (date.today() + timedelta(days=365)).isoformat(),
        }

    @keyword("Generate Jewelry Repair Order")
    def generate_jewelry_repair_order(self, customer_name=None, product=None, repair_type=None, city=None, status=None):
        """Generates a jewelry repair order with estimate, deposit and ready date.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``repair_type`` (default ``None``): Optional repair type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``repair_id``, ``repair_number``, ``customer_name``, ``customer_phone``, ``product_id``, ``product_name``, ``repair_type``, ``description``, ``metal``, ``karat``, ``gemstone``, ``city``, ``branch``, ``received_at``, ``estimated_ready_date``, ``days_required``, ``estimate``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``status``, ``warranty_days``, ``intake_photos_taken``, ``notes``.

        Example:
        | ${result}= | Generate Jewelry Repair Order |
        """
        product = product or self.generate_jewelry_product()
        repair_type = repair_type or random.choice(self.REPAIR_TYPES)
        if repair_type not in self.REPAIR_TYPES:
            repair_type = random.choice(self.REPAIR_TYPES)
        city = city or random.choice(self.CITIES)
        estimate = round(random.uniform(80, 2500), 2)
        deposit = round(estimate * random.choice([0.0, 0.25, 0.5]), 2)
        vat = round(estimate * 0.15, 2)
        now = self._now()
        days = random.randint(1, 14)
        return {
            "repair_id": f"rep_{secrets.token_hex(4)}",
            "repair_number": f"JR-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "product_id": product.get("product_id"),
            "product_name": product.get("name"),
            "repair_type": repair_type,
            "description": f"{repair_type} for {product.get('name')}",
            "metal": product.get("metal"),
            "karat": product.get("karat"),
            "gemstone": product.get("gemstone"),
            "city": city,
            "branch": f"{city} Store {random.randint(1, 4)}",
            "received_at": self._iso(now),
            "estimated_ready_date": (now.date() + timedelta(days=days)).isoformat(),
            "days_required": days,
            "estimate": estimate,
            "vat": vat,
            "total": round(estimate + vat, 2),
            "deposit_paid": deposit,
            "balance_due": round(estimate + vat - deposit, 2),
            "currency": "SAR",
            "status": status or random.choice(["received", "received", "in_progress", "waiting_parts", "ready", "delivered", "cancelled"]),
            "warranty_days": random.choice([30, 60, 90]),
            "intake_photos_taken": random.choice([True, True, False]),
            "notes": random.choice(["", "Customer requests original polish", "Do not resize unless needed", "Stone replacement may be required"]),
        }

    @keyword("Generate Jewelry Sales Order")
    def generate_jewelry_sales_order(self, customer_name=None, products=None, city=None, payment_method=None):
        """Generates a jewelry sales order with line items and 15% VAT.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``products`` (default ``None``): Optional products value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``payment_method`` (default ``None``): Optional payment method value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``city``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``delivery_method``, ``delivery_fee``, ``order_date``, ``status``, ``salesperson``, ``gift_wrap``, ``certificate_booklet``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Jewelry Sales Order |
        """
        if products:
            items_source = list(products)
        else:
            items_source = [self.generate_jewelry_product() for _ in range(random.randint(1, 3))]
        items = []
        subtotal = 0.0
        for product in items_source:
            qty = 1 if int(product.get("stock_quantity", 1)) < 2 else random.randint(1, min(2, int(product.get("stock_quantity", 1))))
            line = round(float(product.get("price", 0)) * qty, 2)
            subtotal += line
            items.append({
                "product_id": product.get("product_id"),
                "name": product.get("name"),
                "quantity": qty,
                "unit_price": float(product.get("price", 0)),
                "line_total": line,
            })
        subtotal = round(subtotal, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        after_discount = round(subtotal - discount, 2)
        vat = round(after_discount * 0.15, 2)
        total = round(after_discount + vat, 2)
        now = self._now()
        return {
            "order_id": f"js_{secrets.token_hex(5)}",
            "order_number": f"JW-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city or random.choice(self.CITIES),
            "items": items,
            "items_count": len(items),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": payment_method or random.choice(["Mada", "Apple Pay", "Cash", "Bank Transfer", "Installments"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "partial"]),
            "delivery_method": random.choice(["In-store pickup", "Home delivery", "Insured courier"]),
            "delivery_fee": random.choice([0.0, 0.0, 50.0, 100.0]),
            "order_date": now.date().isoformat(),
            "status": random.choice(self.ORDER_STATUSES),
            "salesperson": f"rep_{secrets.token_hex(3)}",
            "gift_wrap": random.choice([True, False]),
            "certificate_booklet": random.choice([True, True, False]),
            "notes": random.choice(["", "Customer will pick up", "Requested engraving", "Gift receipt only"]),
            "created_at": self._iso(now),
        }
