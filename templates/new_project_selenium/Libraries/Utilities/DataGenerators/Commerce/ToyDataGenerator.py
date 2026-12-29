import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ToyDataGenerator:
    """
    Robot Framework library for toy-store/toy-safety test data: toy products,
    safety tests, rentals, orders, inventory records and recall notices.

    Examples:
    | ${toy}= | Generate Toy Product | category="Educational" | age_group="3-5y" |
    | ${order}= | Generate Toy Order | items_count=3 |
    | ${recall}= | Generate Toy Recall Notice | toy=${toy} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Educational", "Plush", "Building Blocks", "Dolls", "Action Figures", "Puzzles", "Board Games", "Outdoor", "Baby Toys", "STEM", "RC Vehicles", "Arts & Crafts", "Pretend Play"]
    AGE_GROUPS = ["0-6m", "6-12m", "1-2y", "3-5y", "6-8y", "9-12y", "13+"]
    SAFETY_STANDARDS = ["EN71", "ASTM F963", "GCC", "CE", "ISO 8124", "CPSIA", "SASO"]
    MATERIALS = ["ABS Plastic", "BPA-Free Plastic", "Soft Plush Fabric", "Natural Wood", "Silicone", "Metal", "Recycled Cardboard", "Foam", "Rubber", "Cotton"]
    COLORS = ["Multicolor", "Primary Colors", "Pastel", "Blue", "Pink", "Green", "Yellow", "Red", "Neutral", "Natural Wood"]
    TEST_TYPES = ["Drop Test", "Small Parts / Choke Hazard", "Pull Tension", "Phthalate Content", "Flammability", "Sharp Edge", "Sharp Point", "Heavy Metals", "Battery Safety", "Toxic Paint", "Sound Level", "Age Warning Label"]
    RECALL_REASONS = ["Choking hazard - small parts", "Phthalate above limit", "Battery overheating", "Loose magnets", "Sharp edge found", "Lead in paint", "Detached small part", "Strangulation hazard", "Mold contamination"]
    TOY_PRODUCTS = [
        ("Wooden Stacking Rings", "Baby Toys", "1-2y", 65), ("Alphabet Puzzle", "Puzzles", "3-5y", 45),
        ("STEM Robot Kit", "STEM", "6-8y", 180), ("Plush Teddy Bear", "Plush", "0-6m", 95),
        ("Magnetic Building Tiles", "Building Blocks", "3-5y", 150), ("Junior Chess Set", "Board Games", "6-8y", 85),
        ("RC Monster Truck", "RC Vehicles", "6-8y", 220), ("Watercolor Art Set", "Arts & Crafts", "3-5y", 70),
        ("Princess Doll House", "Dolls", "3-5y", 260), ("Super Hero Figure Set", "Action Figures", "6-8y", 110),
        ("Scooter 3-Wheel", "Outdoor", "3-5y", 240), ("Kids Kitchen Playset", "Pretend Play", "3-5y", 320),
        ("Toddler Shape Sorter", "Educational", "1-2y", 55), ("Drone Mini", "RC Vehicles", "9-12y", 350),
    ]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card", "Gift Card", "Installments"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ToyDataGenerator.FIRST_NAMES)} {random.choice(ToyDataGenerator.LAST_NAMES)}"

    @keyword("Get Toy Categories")
    def get_toy_categories(self):
        """Returns supported toy categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Toy Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Toy Age Groups")
    def get_toy_age_groups(self):
        """Returns supported toy age groups.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Toy Age Groups |
        """
        return list(self.AGE_GROUPS)

    @keyword("Generate Toy Product")
    def generate_toy_product(self, name=None, category=None, age_group=None, price=None, stock_quantity=None):
        """Generates a toy product with safety certs, age group, price and stock.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``age_group`` (default ``None``): Optional age group value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``stock_quantity`` (default ``None``): Optional stock quantity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``toy_id``, ``sku``, ``name``, ``brand``, ``category``, ``age_group``, ``min_age_months``, ``pieces_count``, ``material``, ``color``, ``dimensions_cm``, ``weight_g``, ``price``, ``cost``, ``currency``, ``stock_quantity``, ``reorder_level``, ``battery_required``, ``battery_type``, ``lights``, ``sounds``, ``waterproof``, ``small_parts_warning``, ``choking_hazard``, ``safety_standards``, ``safety_tested``, ``educational``, ``bilingual``, ``rating``, ``reviews_count``, ``status``, ``created_at``, ``length``, ``width``, ``height``, ``0-6m``, ``6-12m``, ``1-2y``, ``3-5y``, ``6-8y``, ``9-12y``, ``13+``.

        Example:
        | ${result}= | Generate Toy Product |
        """
        if name:
            found = next((p for p in self.TOY_PRODUCTS if name.lower() in p[0].lower()), None)
            prod_name, prod_category, prod_age, base = found or (name, category or random.choice(self.CATEGORIES), age_group or random.choice(self.AGE_GROUPS), random.uniform(30, 400))
        elif category:
            pool = [p for p in self.TOY_PRODUCTS if p[1].lower() == str(category).lower()] or self.TOY_PRODUCTS
            prod_name, prod_category, prod_age, base = random.choice(pool)
        else:
            prod_name, prod_category, prod_age, base = random.choice(self.TOY_PRODUCTS)
        if age_group:
            prod_age = age_group
        if prod_age not in self.AGE_GROUPS:
            prod_age = random.choice(self.AGE_GROUPS)
        toy_price = round(float(price), 2) if price is not None else round(float(base) * random.uniform(0.95, 1.25), 2)
        stock = int(stock_quantity) if stock_quantity is not None else random.randint(0, 150)
        small_parts = prod_age in ("0-6m", "6-12m", "1-2y") or random.choice([False, False, True])
        return {
            "toy_id": f"toy_{secrets.token_hex(4)}",
            "sku": f"TY-{prod_category[:3].upper()}-{random.randint(1000, 9999)}",
            "name": prod_name,
            "brand": random.choice(["ToyLand", "SmartKids", "Little Genius", "FunTime", "Green Toys", "Saudi Toys", "Imported Brand"]),
            "category": prod_category,
            "age_group": prod_age,
            "min_age_months": {"0-6m": 0, "6-12m": 6, "1-2y": 12, "3-5y": 36, "6-8y": 72, "9-12y": 108, "13+": 156}.get(prod_age, 36),
            "pieces_count": random.randint(1, 250),
            "material": random.choice(self.MATERIALS),
            "color": random.choice(self.COLORS),
            "dimensions_cm": {"length": random.randint(5, 80), "width": random.randint(5, 60), "height": random.randint(3, 60)},
            "weight_g": random.randint(50, 6500),
            "price": toy_price,
            "cost": round(toy_price * random.uniform(0.35, 0.6), 2),
            "currency": "SAR",
            "stock_quantity": stock,
            "reorder_level": random.choice([5, 10, 20]),
            "battery_required": random.choice([True, False]),
            "battery_type": random.choice(["AA x2", "AA x4", "AAA x3", "Rechargeable", "Button cell", "None"]),
            "lights": random.choice([True, False]),
            "sounds": random.choice([True, False]),
            "waterproof": random.choice([True, False]),
            "small_parts_warning": small_parts and prod_age not in ("0-6m", "6-12m"),
            "choking_hazard": small_parts and prod_age in ("0-6m", "6-12m", "1-2y"),
            "safety_standards": random.sample(self.SAFETY_STANDARDS, k=random.randint(2, 4)),
            "safety_tested": random.choice([True, True, False]),
            "educational": prod_category in ("Educational", "STEM", "Puzzles", "Building Blocks"),
            "bilingual": random.choice([True, False]) if prod_category == "Educational" else False,
            "rating": round(random.uniform(3.5, 5.0), 1),
            "reviews_count": random.randint(0, 900),
            "status": "out_of_stock" if stock == 0 else random.choice(["active", "active", "active", "new", "discontinued", "recalled"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Toy Safety Test")
    def generate_toy_safety_test(self, toy=None, test_type=None, lab_name=None, status=None):
        """Generates a toy safety test record with standard, result, lab and certificate.

        Arguments:
        - ``toy`` (default ``None``): Optional toy value; the default or a generated value is used when omitted.
        - ``test_type`` (default ``None``): Optional driving test type override.
        - ``lab_name`` (default ``None``): Optional lab name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``report_number``, ``toy_id``, ``toy_name``, ``sku``, ``age_group``, ``test_type``, ``standard``, ``lab_name``, ``lab_accreditation``, ``sample_size``, ``test_date``, ``result``, ``measured_value``, ``limit_value``, ``failure_reason``, ``certificate_number``, ``certificate_expiry``, ``retest_required``, ``retest_date``, ``inspector``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Toy Safety Test |
        """
        toy = toy or self.generate_toy_product()
        test_type = test_type or random.choice(self.TEST_TYPES)
        if test_type not in self.TEST_TYPES:
            test_type = random.choice(self.TEST_TYPES)
        standard = random.choice(toy.get("safety_standards", self.SAFETY_STANDARDS))
        passed = random.choice([True, True, True, False])
        tested = date.today() - timedelta(days=random.randint(0, 120))
        return {
            "test_id": f"tst_{secrets.token_hex(4)}",
            "report_number": f"TS-{tested.year}-{random.randint(10000, 99999)}",
            "toy_id": toy.get("toy_id"),
            "toy_name": toy.get("name"),
            "sku": toy.get("sku"),
            "age_group": toy.get("age_group"),
            "test_type": test_type,
            "standard": standard,
            "lab_name": lab_name or random.choice(["Saudi Standards Lab", "Gulf Testing Center", "Intertek", "SGS", "TUV Rheinland", "Bureau Veritas"]),
            "lab_accreditation": random.choice(["ISO 17025", "ILAC-MRA", "SASO Approved", "GAC Accredited"]),
            "sample_size": random.randint(1, 20),
            "test_date": tested.isoformat(),
            "result": "pass" if passed else "fail",
            "measured_value": round(random.uniform(0.01, 12.0), 2),
            "limit_value": round(random.uniform(1.0, 15.0), 2),
            "failure_reason": None if passed else random.choice(["Exceeded limit", "Small part detached", "Sharp edge found", "Label missing", "Phthalate above threshold"]),
            "certificate_number": f"CERT-{random.randint(100000, 999999)}" if passed else None,
            "certificate_expiry": (tested + timedelta(days=random.choice([365, 730, 1095]))).isoformat() if passed else None,
            "retest_required": not passed,
            "retest_date": (tested + timedelta(days=random.randint(7, 30))).isoformat() if not passed else None,
            "inspector": self._person(),
            "status": status or ("passed" if passed else random.choice(["failed", "retest_required", "under_review"])),
            "notes": random.choice(["", "Meets age grading", "Warning label approved", "Packaging updated", "Small parts warning required"]),
        }

    @keyword("Generate Toy Rental")
    def generate_toy_rental(self, toy=None, customer_name=None, days=None, start_days_from_now=None, status=None):
        """Generates a toy rental with duration, fee, deposit, cleaning fee and condition.

        Arguments:
        - ``toy`` (default ``None``): Optional toy value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``start_days_from_now`` (default ``None``): Optional day offset/value for start days from now; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``toy_id``, ``toy_name``, ``category``, ``age_group``, ``customer_name``, ``customer_phone``, ``start_date``, ``end_date``, ``days``, ``daily_fee``, ``rental_fee``, ``cleaning_fee``, ``deposit``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``pickup_branch``, ``delivery_included``, ``condition_on_pickup``, ``condition_on_return``, ``damage_reported``, ``damage_notes``, ``deposit_refunded``, ``cleaning_required``, ``sanitized``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Toy Rental |
        """
        toy = toy or self.generate_toy_product()
        customer_name = customer_name or self._person()
        start = date.today() + timedelta(days=int(start_days_from_now) if start_days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5]))
        days_count = int(days) if days is not None else random.choice([1, 2, 3, 5, 7, 14])
        daily_fee = round(max(5.0, float(toy.get("price", 100)) * 0.08), 2)
        rental_fee = round(daily_fee * days_count, 2)
        cleaning_fee = round(random.uniform(0, 25), 2)
        deposit = round(float(toy.get("price", 100)) * 0.5, 2)
        vat = round((rental_fee + cleaning_fee) * 0.15, 2)
        return {
            "rental_id": f"trnt_{secrets.token_hex(5)}",
            "rental_number": f"TRT-{start.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "toy_id": toy.get("toy_id"),
            "toy_name": toy.get("name"),
            "category": toy.get("category"),
            "age_group": toy.get("age_group"),
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=days_count)).isoformat(),
            "days": days_count,
            "daily_fee": daily_fee,
            "rental_fee": rental_fee,
            "cleaning_fee": cleaning_fee,
            "deposit": deposit,
            "vat": vat,
            "total": round(rental_fee + cleaning_fee + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "pending", "partial"]),
            "pickup_branch": random.choice(["Riyadh Main Store", "Jeddah Corniche Branch", "Dammam Mall Branch", "Home Delivery"]),
            "delivery_included": random.choice([True, False]),
            "condition_on_pickup": random.choice(["new", "excellent", "good"]),
            "condition_on_return": random.choice([None, "excellent", "good", "damaged", "missing_parts"]) if random.random() < 0.5 else None,
            "damage_reported": random.choice([False, False, False, True]),
            "damage_notes": random.choice([None, None, "Missing piece", "Broken wheel", "Stained plush", "Box damaged"]),
            "deposit_refunded": random.choice([True, True, False]),
            "cleaning_required": random.choice([True, False]),
            "sanitized": random.choice([True, True, False]),
            "status": status or random.choice(["reserved", "picked_up", "with_customer", "returned", "returned", "late", "cancelled", "damaged"]),
            "notes": random.choice(["", "Birthday rental", "Call before return", "Include all pieces", "Sanitize before next rental"]),
        }

    @keyword("Generate Toy Order")
    def generate_toy_order(self, customer_name=None, toys=None, items_count=None, city=None, status=None):
        """Generates a toy order with item lines, discount, VAT, shipping and gift wrap.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``toys`` (default ``None``): Optional toys value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``city``, ``delivery_address``, ``items``, ``items_count``, ``total_quantity``, ``subtotal``, ``discount``, ``shipping_fee``, ``gift_wrap``, ``gift_wrap_fee``, ``gift_message``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``delivery_method``, ``delivery_date``, ``status``, ``created_at``, ``notes``.

        Example:
        | ${result}= | Generate Toy Order |
        """
        if toys:
            toys_source = list(toys)
        else:
            count = int(items_count) if items_count is not None else random.randint(1, 4)
            toys_source = [self.generate_toy_product() for _ in range(count)]
        lines = []
        subtotal = 0.0
        for toy in toys_source:
            qty = random.randint(1, 2)
            unit = float(toy.get("price", 100))
            line = round(unit * qty, 2)
            subtotal += line
            lines.append({"toy_id": toy.get("toy_id"), "name": toy.get("name"), "age_group": toy.get("age_group"), "quantity": qty, "unit_price": unit, "line_total": line})
        subtotal = round(subtotal, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        shipping = random.choice([0.0, 0.0, 20.0, 35.0])
        gift_wrap = random.choice([True, False])
        gift_fee = round(random.uniform(10, 35), 2) if gift_wrap else 0.0
        vat = round((subtotal - discount + shipping + gift_fee) * 0.15, 2)
        now = self._now()
        city = city or random.choice(self.CITIES)
        return {
            "order_id": f"tord_{secrets.token_hex(5)}",
            "order_number": f"TOY-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "delivery_address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {city}",
            "items": lines,
            "items_count": len(lines),
            "total_quantity": sum(line["quantity"] for line in lines),
            "subtotal": subtotal,
            "discount": discount,
            "shipping_fee": shipping,
            "gift_wrap": gift_wrap,
            "gift_wrap_fee": gift_fee,
            "gift_message": random.choice(["", "Happy Birthday!", "Enjoy your gift", "Congratulations"]) if gift_wrap else "",
            "vat": vat,
            "total": round(subtotal - discount + shipping + gift_fee + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "failed"]),
            "delivery_method": random.choice(["Standard delivery", "Express delivery", "Store pickup", "Same day delivery"]),
            "delivery_date": (now.date() + timedelta(days=random.choice([0, 1, 2, 3, 5]))).isoformat(),
            "status": status or random.choice(["new", "confirmed", "packed", "shipped", "delivered", "delivered", "cancelled", "returned"]),
            "created_at": self._iso(now),
            "notes": random.choice(["", "Birthday gift", "Leave with security", "Gift receipt only", "Call before delivery"]),
        }

    @keyword("Generate Toy Inventory Record")
    def generate_toy_inventory_record(self, toy=None, warehouse=None, city=None):
        """Generates a toy inventory record with bin location, quantities, reorder and count.

        Arguments:
        - ``toy`` (default ``None``): Optional toy value; the default or a generated value is used when omitted.
        - ``warehouse`` (default ``None``): Optional warehouse value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``inventory_id``, ``toy_id``, ``sku``, ``toy_name``, ``category``, ``warehouse``, ``city``, ``zone``, ``aisle``, ``bin``, ``quantity_on_hand``, ``reserved_quantity``, ``damaged_quantity``, ``available_quantity``, ``reorder_level``, ``reorder_needed``, ``unit_cost``, ``total_value``, ``currency``, ``last_count_date``, ``last_received_date``, ``status``, ``updated_at``.

        Example:
        | ${result}= | Generate Toy Inventory Record |
        """
        toy = toy or self.generate_toy_product()
        city = city or random.choice(self.CITIES)
        qty = random.randint(0, 200)
        reserved = min(qty, random.randint(0, max(1, qty // 5))) if qty else 0
        damaged = random.randint(0, max(0, qty // 30))
        reorder = random.choice([5, 10, 15, 20])
        return {
            "inventory_id": f"tinv_{secrets.token_hex(4)}",
            "toy_id": toy.get("toy_id"),
            "sku": toy.get("sku"),
            "toy_name": toy.get("name"),
            "category": toy.get("category"),
            "warehouse": warehouse or f"{city} Distribution Center",
            "city": city,
            "zone": random.choice(["A", "B", "C", "D", "E"]),
            "aisle": f"{random.choice(['A', 'B', 'C'])}{random.randint(1, 20)}",
            "bin": f"{random.randint(1, 8)}-{random.randint(1, 30)}",
            "quantity_on_hand": qty,
            "reserved_quantity": reserved,
            "damaged_quantity": damaged,
            "available_quantity": max(0, qty - reserved - damaged),
            "reorder_level": reorder,
            "reorder_needed": max(0, qty - reserved - damaged) <= reorder,
            "unit_cost": toy.get("cost", 50),
            "total_value": round(qty * float(toy.get("cost", 50)), 2),
            "currency": "SAR",
            "last_count_date": (date.today() - timedelta(days=random.randint(0, 60))).isoformat(),
            "last_received_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "status": "out_of_stock" if qty == 0 else random.choice(["in_stock", "in_stock", "in_stock", "low_stock", "quarantined", "damaged"]),
            "updated_at": self._iso(self._now()),
        }

    @keyword("Generate Toy Recall Notice")
    def generate_toy_recall_notice(self, toy=None, reason=None, authority=None, status=None):
        """Generates a toy recall notice with affected batches, units, remedy and status.

        Arguments:
        - ``toy`` (default ``None``): Optional toy value; the default or a generated value is used when omitted.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.
        - ``authority`` (default ``None``): Optional permit authority override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``recall_id``, ``recall_number``, ``toy_id``, ``toy_name``, ``sku``, ``brand``, ``category``, ``reason``, ``hazard_description``, ``authority``, ``announced_date``, ``affected_batch_from``, ``affected_batch_to``, ``units_affected``, ``units_returned``, ``distribution_countries``, ``sold_online``, ``remedy``, ``consumer_action``, ``contact_phone``, ``contact_email``, ``recall_ends_date``, ``refund_value``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Toy Recall Notice |
        """
        toy = toy or self.generate_toy_product()
        reason = reason or random.choice(self.RECALL_REASONS)
        if reason not in self.RECALL_REASONS:
            reason = random.choice(self.RECALL_REASONS)
        announced = date.today() - timedelta(days=random.randint(0, 90))
        start_batch = random.randint(10000, 90000)
        return {
            "recall_id": f"rcl_{secrets.token_hex(4)}",
            "recall_number": f"RCL-{announced.year}-{random.randint(1000, 9999)}",
            "toy_id": toy.get("toy_id"),
            "toy_name": toy.get("name"),
            "sku": toy.get("sku"),
            "brand": toy.get("brand"),
            "category": toy.get("category"),
            "reason": reason,
            "hazard_description": f"Potential {reason.lower()} identified during quality monitoring.",
            "authority": authority or random.choice(["Saudi Standards Authority", "Ministry of Commerce", "Consumer Protection", "Manufacturer Voluntary Recall", "GCC Standardization Organization"]),
            "announced_date": announced.isoformat(),
            "affected_batch_from": f"B{start_batch}",
            "affected_batch_to": f"B{start_batch + random.randint(100, 5000)}",
            "units_affected": random.randint(100, 50000),
            "units_returned": random.randint(0, 10000),
            "distribution_countries": random.sample(["Saudi Arabia", "UAE", "Kuwait", "Qatar", "Bahrain", "Oman", "Jordan", "Egypt"], k=random.randint(1, 4)),
            "sold_online": random.choice([True, False]),
            "remedy": random.choice(["Full refund", "Replacement", "Repair kit", "Store credit", "Stop use and return"]),
            "consumer_action": "Stop using the toy immediately and return it to the nearest store or contact customer service.",
            "contact_phone": f"+966800{random.randint(1000000, 9999999)}",
            "contact_email": f"recall_{secrets.token_hex(3)}@example.sa",
            "recall_ends_date": (announced + timedelta(days=random.choice([90, 180, 365]))).isoformat(),
            "refund_value": float(toy.get("price", 100)),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "monitoring", "closed", "expired"]),
            "notes": random.choice(["", "Do not sell remaining stock", "Notify online customers", "Quarantine affected batches"]),
        }
