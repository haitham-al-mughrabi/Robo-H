import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class StationeryDataGenerator:
    """
    Robot Framework library for stationery/office-supply test data: products,
    office supply orders, school supply kits, inventory counts, supplier quotes,
    subscriptions and custom stationery orders.

    Examples:
    | ${product}= | Generate Stationery Product | category="Notebooks" |
    | ${order}= | Generate Office Supply Order | items_count=4 |
    | ${kit}= | Generate School Supply Kit | grade="Grade 4" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Paper", "Notebooks", "Pens", "Pencils", "Markers", "Office Supplies", "School Supplies", "Art Supplies", "Filing", "Desk Accessories", "Ink & Toner", "Packaging"]
    PRODUCTS = [
        ("A4 Copy Paper 80gsm", "Paper", "ream", 18), ("A3 Copy Paper", "Paper", "ream", 32),
        ("Hardcover Notebook A5", "Notebooks", "piece", 25), ("Spiral Notebook 200 pages", "Notebooks", "piece", 14),
        ("Ballpoint Pen Blue", "Pens", "box", 22), ("Gel Pen Set", "Pens", "set", 35),
        ("HB Pencils", "Pencils", "pack", 12), ("Mechanical Pencil 0.5mm", "Pencils", "piece", 16),
        ("Whiteboard Marker Set", "Markers", "set", 28), ("Highlighter Pack", "Markers", "pack", 18),
        ("Stapler Medium", "Office Supplies", "piece", 35), ("Staples 24/6", "Office Supplies", "box", 8),
        ("Sticky Notes 76x76", "Office Supplies", "pad", 9), ("Paper Clips 33mm", "Office Supplies", "box", 7),
        ("Watercolor Paint Set", "Art Supplies", "set", 55), ("Sketchbook A4", "Art Supplies", "piece", 30),
        ("Lever Arch File", "Filing", "piece", 24), ("Document Wallet", "Filing", "piece", 10),
        ("Desk Organizer", "Desk Accessories", "piece", 45), ("Letter Tray", "Desk Accessories", "piece", 32),
        ("Ink Cartridge Black", "Ink & Toner", "piece", 95), ("Toner Cartridge", "Ink & Toner", "piece", 280),
        ("Bubble Wrap Roll", "Packaging", "roll", 40), ("Courier Bags 10 pack", "Packaging", "pack", 25),
    ]
    BRANDS = ["Saudi Stationery", "OfficePro", "PaperMate", "Pilot", "Faber-Castell", "Deli", "HP", "Canon", "Local Brand", "EcoLine"]
    COLORS = ["Blue", "Black", "Red", "Green", "Assorted", "White", "Yellow", "Pastel", "Multicolor"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "Bank Transfer", "Credit Card", "Purchase Order", "Cash"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    DEPARTMENTS = ["Administration", "Finance", "HR", "IT", "Marketing", "Operations", "Sales", "Legal", "Procurement", "Training"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(StationeryDataGenerator.FIRST_NAMES)} {random.choice(StationeryDataGenerator.LAST_NAMES)}"

    @keyword("Get Stationery Categories")
    def get_stationery_categories(self):
        """Returns supported stationery categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Stationery Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Stationery Products")
    def get_stationery_products(self):
        """Returns sample stationery products with category and unit price.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``product``, ``category``, ``unit``, ``price``, ``currency``.

        Example:
        | ${values}= | Get Stationery Products |
        """
        return [{"product": name, "category": category, "unit": unit, "price": price, "currency": "SAR"} for name, category, unit, price in self.PRODUCTS]

    @keyword("Generate Stationery Product")
    def generate_stationery_product(self, name=None, category=None, price=None, stock_quantity=None):
        """Generates a stationery product with SKU, unit, pack size, price and stock.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``stock_quantity`` (default ``None``): Optional stock quantity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``name``, ``category``, ``brand``, ``unit``, ``pack_size``, ``color``, ``material``, ``size``, ``barcode``, ``price``, ``cost``, ``currency``, ``stock_quantity``, ``reorder_level``, ``reorder_needed``, ``eco_friendly``, ``recycled_content_percent``, ``shelf_life_months``, ``supplier``, ``tax_inclusive``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Stationery Product |
        """
        if name:
            found = next((p for p in self.PRODUCTS if name.lower() in p[0].lower()), None)
            prod_name, prod_category, unit, base = found or (name, category or random.choice(self.CATEGORIES), "piece", random.uniform(5, 100))
        elif category:
            pool = [p for p in self.PRODUCTS if p[1].lower() == str(category).lower()] or self.PRODUCTS
            prod_name, prod_category, unit, base = random.choice(pool)
        else:
            prod_name, prod_category, unit, base = random.choice(self.PRODUCTS)
        price_value = round(float(price), 2) if price is not None else round(float(base) * random.uniform(0.95, 1.2), 2)
        stock = int(stock_quantity) if stock_quantity is not None else random.randint(0, 400)
        return {
            "product_id": f"stn_{secrets.token_hex(4)}",
            "sku": f"ST-{prod_category[:3].upper()}-{random.randint(10000, 99999)}",
            "name": prod_name,
            "category": prod_category,
            "brand": random.choice(self.BRANDS),
            "unit": unit,
            "pack_size": random.choice([1, 1, 2, 5, 10, 12, 24, 50, 100]),
            "color": random.choice(self.COLORS),
            "material": random.choice(["Paper", "Plastic", "Metal", "Wood", "Fabric", "Cardboard", "Mixed"]),
            "size": random.choice(["A4", "A5", "A3", "B5", "Letter", "Small", "Medium", "Large", "Standard"]),
            "barcode": f"{random.randint(6000000000000, 6999999999999)}",
            "price": price_value,
            "cost": round(price_value * random.uniform(0.45, 0.68), 2),
            "currency": "SAR",
            "stock_quantity": stock,
            "reorder_level": random.choice([10, 20, 50, 100]),
            "reorder_needed": stock <= 20,
            "eco_friendly": random.choice([False, False, True]),
            "recycled_content_percent": random.choice([0, 0, 30, 50, 70, 100]),
            "shelf_life_months": random.choice([None, 24, 36, 60]),
            "supplier": random.choice(["Saudi Paper Co.", "Gulf Office Supplies", "Al Noor Stationery", "Imported - China", "Local Manufacturer"]),
            "tax_inclusive": random.choice([True, True, False]),
            "status": "out_of_stock" if stock == 0 else random.choice(["active", "active", "active", "promotion", "discontinued"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Office Supply Order")
    def generate_office_supply_order(self, company_name=None, customer_name=None, department=None, items_count=None, city=None, status=None):
        """Generates an office supply order with requester, items, VAT, terms and delivery.

        Arguments:
        - ``company_name`` (default ``None``): Optional company name override.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``requisition_number``, ``company_name``, ``customer_name``, ``department``, ``cost_center``, ``city``, ``delivery_address``, ``items``, ``items_count``, ``total_quantity``, ``subtotal``, ``discount``, ``shipping_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``payment_terms``, ``delivery_date``, ``delivery_method``, ``packaging_requested``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Office Supply Order |
        """
        customer_name = customer_name or self._person()
        department = department or random.choice(self.DEPARTMENTS)
        count = int(items_count) if items_count is not None else random.randint(2, 8)
        lines = []
        subtotal = 0.0
        for _ in range(count):
            product = self.generate_stationery_product()
            qty = random.choice([1, 2, 5, 10, 20, 50])
            line = round(qty * float(product["price"]), 2)
            subtotal += line
            lines.append({"product_id": product["product_id"], "sku": product["sku"], "product_name": product["name"], "category": product["category"], "quantity": qty, "unit": product["unit"], "unit_price": product["price"], "line_total": line})
        subtotal = round(subtotal, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        after = round(subtotal - discount, 2)
        shipping = random.choice([0.0, 0.0, 25.0, 50.0])
        vat = round((after + shipping) * 0.15, 2)
        now = self._now()
        city = city or random.choice(self.CITIES)
        return {
            "order_id": f"oso_{secrets.token_hex(5)}",
            "order_number": f"OS-{now.year}-{random.randint(10000, 99999)}",
            "requisition_number": f"REQ-{random.randint(100000, 999999)}",
            "company_name": company_name or random.choice(["Al Noor Group", "Saudi Tech Co.", "Riyadh Holdings", "Gulf Logistics", "Public Authority"]),
            "customer_name": customer_name,
            "department": department,
            "cost_center": f"CC-{random.randint(100, 999)}",
            "city": city,
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {city}",
            "items": lines,
            "items_count": len(lines),
            "total_quantity": sum(l["quantity"] for l in lines),
            "subtotal": subtotal,
            "discount": discount,
            "shipping_fee": shipping,
            "vat": vat,
            "total": round(after + shipping + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "pending", "on_account"]),
            "payment_terms": random.choice(["Net 15", "Net 30", "Net 45", "Paid upfront", "PO 30 days"]),
            "delivery_date": (now.date() + timedelta(days=random.choice([1, 2, 3, 5, 7]))).isoformat(),
            "delivery_method": random.choice(["Office delivery", "Warehouse delivery", "Branch delivery", "Courier", "Pickup"]),
            "packaging_requested": random.choice(["Standard", "Separate by department", "Eco packaging", "Palletized"]),
            "status": status or random.choice(["draft", "submitted", "approved", "approved", "processing", "shipped", "delivered", "delivered", "cancelled"]),
            "notes": random.choice(["", "Deliver before 10 AM", "Call procurement office", "Urgent request", "Attach delivery note"]),
            "created_at": self._iso(now - timedelta(hours=random.randint(1, 120))),
        }

    @keyword("Generate School Supply Kit")
    def generate_school_supply_kit(self, kit_name=None, grade=None, student_count=None, school_name=None, status=None):
        """Generates a school supply kit with items per student, quantities, cost and totals.

        Arguments:
        - ``kit_name`` (default ``None``): Optional kit name override; a realistic value is chosen when omitted.
        - ``grade`` (default ``None``): Optional grade value; the default or a generated value is used when omitted.
        - ``student_count`` (default ``None``): Optional number of student items; randomized when omitted.
        - ``school_name`` (default ``None``): Optional school name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``kit_id``, ``kit_code``, ``name``, ``grade``, ``school_name``, ``academic_year``, ``term``, ``student_count``, ``items``, ``items_count``, ``items_per_student``, ``cost_per_student``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``delivery_date``, ``delivery_location``, ``custom_branding``, ``status``, ``prepared_by``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate School Supply Kit |
        """
        grade = grade or random.choice(["KG1", "KG2", "Grade 1", "Grade 2", "Grade 3", "Grade 4", "Grade 5", "Grade 6", "Grade 7", "Grade 8", "Grade 9", "Grade 10", "Grade 11", "Grade 12"])
        students = int(student_count) if student_count is not None else random.choice([20, 25, 30, 35, 40, 50])
        base_items = [
            ("Notebook 100 pages", 3, 8), ("Pencils", 2, 6), ("Blue Pens", 2, 4), ("Eraser", 1, 2),
            ("Pencil Case", 1, 1), ("Ruler 30cm", 1, 1), ("Colored Pencils", 1, 1), ("Glue Stick", 1, 2),
            ("Sketchbook", 1, 1), ("File Folder", 2, 4),
        ]
        selected = random.sample(base_items, k=random.randint(5, len(base_items)))
        lines = []
        total_per_student = 0.0
        for name, min_qty, max_qty in selected:
            qty_per_student = random.randint(min_qty, max_qty)
            unit_price = round(random.uniform(2, 35), 2)
            total_qty = qty_per_student * students
            line_total = round(unit_price * total_qty, 2)
            total_per_student += qty_per_student * unit_price
            lines.append({"item_name": name, "quantity_per_student": qty_per_student, "total_quantity": total_qty, "unit_price": unit_price, "line_total": line_total})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        vat = round(subtotal * 0.15, 2)
        today = date.today()
        return {
            "kit_id": f"ssk_{secrets.token_hex(4)}",
            "kit_code": f"KIT-{grade.replace(' ', '')}-{random.randint(100, 999)}",
            "name": kit_name or f"{grade} Back-to-School Kit {today.year}",
            "grade": grade,
            "school_name": school_name or random.choice(["Riyadh International School", "Al Noor Private School", "Gulf British Academy", "Saudi Public School", "Desert Bloom School"]),
            "academic_year": f"{today.year}/{today.year + 1}",
            "term": random.choice(["Term 1", "Term 2", "Term 3", "Full Year"]),
            "student_count": students,
            "items": lines,
            "items_count": len(lines),
            "items_per_student": sum(l["quantity_per_student"] for l in lines),
            "cost_per_student": round(total_per_student, 2),
            "subtotal": subtotal,
            "discount": round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2),
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "delivery_date": (today + timedelta(days=random.choice([7, 14, 21, 30]))).isoformat(),
            "delivery_location": random.choice(["School store", "Classrooms", "School warehouse", "Parent pickup distribution"]),
            "custom_branding": random.choice([True, False]),
            "status": status or random.choice(["draft", "quoted", "confirmed", "confirmed", "packing", "delivered", "delivered", "cancelled"]),
            "prepared_by": self._person(),
            "notes": random.choice(["", "Names printed on notebooks", "Separate bags per student", "Include parent thank-you card"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
        }

    @keyword("Generate Stationery Inventory Count")
    def generate_stationery_inventory_count(self, location=None, items_count=None, counted_by=None, status=None):
        """Generates a stationery stock count with expected/actual quantities and discrepancies.

        Arguments:
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``counted_by`` (default ``None``): Optional counted by value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``count_id``, ``count_number``, ``location``, ``count_date``, ``counted_by``, ``verified_by``, ``items_count``, ``lines``, ``items_with_discrepancy``, ``overage_items``, ``shortage_items``, ``total_discrepancy_value``, ``currency``, ``recount_required``, ``recount_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Stationery Inventory Count |
        """
        location = location or random.choice(["Main Store", "Riyadh Warehouse", "Jeddah Branch", "Dammam Branch", "School Store", "Office Storage"])
        count = int(items_count) if items_count is not None else random.randint(3, 10)
        lines = []
        total_discrepancy_value = 0.0
        for _ in range(count):
            product = self.generate_stationery_product()
            expected = random.randint(10, 300)
            actual = max(0, expected + random.randint(-15, 8))
            diff = actual - expected
            value = round(diff * float(product["price"]), 2)
            total_discrepancy_value += value
            lines.append({"product_id": product["product_id"], "product_name": product["name"], "sku": product["sku"], "expected_quantity": expected, "actual_quantity": actual, "difference": diff, "unit_cost": product["price"], "difference_value": value})
        today = date.today()
        return {
            "count_id": f"sic_{secrets.token_hex(4)}",
            "count_number": f"CNT-{today.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "location": location,
            "count_date": today.isoformat(),
            "counted_by": counted_by or self._person(),
            "verified_by": self._person(),
            "items_count": len(lines),
            "lines": lines,
            "items_with_discrepancy": sum(1 for l in lines if l["difference"] != 0),
            "overage_items": sum(1 for l in lines if l["difference"] > 0),
            "shortage_items": sum(1 for l in lines if l["difference"] < 0),
            "total_discrepancy_value": round(total_discrepancy_value, 2),
            "currency": "SAR",
            "recount_required": abs(total_discrepancy_value) > 500 or any(abs(l["difference"]) > 10 for l in lines),
            "recount_date": (today + timedelta(days=random.choice([1, 2, 3]))).isoformat() if abs(total_discrepancy_value) > 500 else None,
            "status": status or random.choice(["in_progress", "completed", "completed", "discrepancy_review", "approved"]),
            "notes": random.choice(["", "System quantities updated", "Check receiving invoices", "Damaged stock written off"]),
        }

    @keyword("Generate Supplier Quote")
    def generate_supplier_quote(self, supplier_name=None, items_count=None, validity_days=None, status=None):
        """Generates a stationery supplier quotation with lines, delivery, VAT and validity.

        Arguments:
        - ``supplier_name`` (default ``None``): Optional supplier name override; a realistic value is chosen when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``validity_days`` (default ``None``): Optional day offset/value for validity days; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``supplier_name``, ``supplier_contact``, ``items``, ``items_count``, ``subtotal``, ``delivery_fee``, ``vat``, ``total``, ``currency``, ``payment_terms``, ``issue_date``, ``valid_until``, ``validity_days``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Supplier Quote |
        """
        supplier_name = supplier_name or random.choice(["Saudi Paper Co.", "Gulf Office Supplies", "Al Noor Stationery", "OfficePro Trading", "EcoLine Distributors"])
        count = int(items_count) if items_count is not None else random.randint(2, 6)
        lines = []
        subtotal = 0.0
        for _ in range(count):
            product = self.generate_stationery_product()
            qty = random.choice([10, 25, 50, 100, 200])
            unit_price = round(float(product["price"]) * random.uniform(0.75, 0.95), 2)
            line = round(qty * unit_price, 2)
            subtotal += line
            lines.append({"product_name": product["name"], "category": product["category"], "quantity": qty, "unit": product["unit"], "unit_price": unit_price, "line_total": line, "lead_time_days": random.choice([1, 2, 3, 5, 7, 14])})
        subtotal = round(subtotal, 2)
        delivery = random.choice([0.0, 0.0, 50.0, 100.0])
        vat = round((subtotal + delivery) * 0.15, 2)
        validity = int(validity_days) if validity_days is not None else random.choice([7, 14, 30, 45])
        today = date.today()
        return {
            "quote_id": f"suq_{secrets.token_hex(4)}",
            "quote_number": f"SQ-{today.year}-{random.randint(10000, 99999)}",
            "supplier_name": supplier_name,
            "supplier_contact": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "items": lines,
            "items_count": len(lines),
            "subtotal": subtotal,
            "delivery_fee": delivery,
            "vat": vat,
            "total": round(subtotal + delivery + vat, 2),
            "currency": "SAR",
            "payment_terms": random.choice(["Net 30", "Net 45", "50% advance", "Cash on delivery", "Net 15"]),
            "issue_date": today.isoformat(),
            "valid_until": (today + timedelta(days=validity)).isoformat(),
            "validity_days": validity,
            "status": status or random.choice(["received", "revised", "accepted", "accepted", "rejected", "expired"]),
            "notes": random.choice(["", "Prices include delivery", "Bulk discount applied", "Confirm stock before order", "Lead time subject to quantity"]),
        }

    @keyword("Generate Stationery Subscription")
    def generate_stationery_subscription(self, customer_name=None, plan=None, frequency=None, city=None, status=None):
        """Generates a stationery box subscription with box items, price and next delivery.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``frequency`` (default ``None``): Optional frequency value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``customer_name``, ``customer_phone``, ``city``, ``delivery_address``, ``plan``, ``frequency``, ``items_preview``, ``items_count``, ``price``, ``currency``, ``payment_method``, ``start_date``, ``next_delivery_date``, ``days_until_next_delivery``, ``preferred_day``, ``customizable``, ``auto_renew``, ``deliveries_completed``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Stationery Subscription |
        """
        plan = plan or random.choice(["Personal Monthly Box", "Office Essentials", "Student Box", "Art & Craft Box", "Executive Desk Box", "School Term Box"])
        frequency = frequency or random.choice(["Monthly", "Bi-Weekly", "Quarterly", "Term-based"])
        price_map = {"Personal Monthly Box": 120, "Office Essentials": 350, "Student Box": 95, "Art & Craft Box": 165, "Executive Desk Box": 420, "School Term Box": 480}
        price = float(price_map.get(plan, 150))
        items = random.sample([p[0] for p in self.PRODUCTS], k=min(len([p[0] for p in self.PRODUCTS]), random.randint(4, 9)))
        start = date.today() - timedelta(days=random.randint(0, 120))
        next_delivery = date.today() + timedelta(days=random.choice([1, 3, 7, 14, 30]))
        return {
            "subscription_id": f"sbs_{secrets.token_hex(4)}",
            "subscription_number": f"SUB-{random.randint(100000, 999999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city or random.choice(self.CITIES),
            "delivery_address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {city or random.choice(self.CITIES)}",
            "plan": plan,
            "frequency": frequency,
            "items_preview": items,
            "items_count": len(items),
            "price": price,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer"]),
            "start_date": start.isoformat(),
            "next_delivery_date": next_delivery.isoformat(),
            "days_until_next_delivery": (next_delivery - date.today()).days,
            "preferred_day": random.choice(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"]),
            "customizable": random.choice([True, True, False]),
            "auto_renew": random.choice([True, True, False]),
            "deliveries_completed": random.randint(0, 18),
            "status": status or random.choice(["active", "active", "active", "paused", "cancelled", "expired"]),
            "notes": random.choice(["", "Leave with reception", "No plastic packaging", "Add extra notebooks", "Gift subscription"]),
        }

    @keyword("Generate Custom Stationery Order")
    def generate_custom_stationery_order(self, customer_name=None, product_type=None, quantity=None, status=None):
        """Generates a custom printed stationery order with design, proof and pricing.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``product_type`` (default ``None``): Optional product type override; a realistic value is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``company_name``, ``customer_phone``, ``product_type``, ``quantity``, ``paper_stock``, ``size``, ``color_mode``, ``finishing``, ``design_provided``, ``design_fee``, ``design_notes``, ``unit_price``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``proof_required``, ``proof_sent``, ``proof_approved``, ``order_date``, ``due_date``, ``days_until_due``, ``delivery_method``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Custom Stationery Order |
        """
        product_type = product_type or random.choice(["Business Cards", "Letterhead", "Envelopes", "Notebooks", "Folders", "NCR Forms", "Stamps", "ID Cards", "Presentation Folders", "Stickers"])
        qty = int(quantity) if quantity is not None else random.choice([100, 250, 500, 1000, 2000, 5000])
        unit_price = round(random.uniform(0.15, 3.5) if product_type in ("Business Cards", "Stickers", "ID Cards") else random.uniform(0.5, 18.0), 2)
        subtotal = round(qty * unit_price, 2)
        design_fee = round(random.uniform(0, 350), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal + design_fee - discount) * 0.15, 2)
        today = date.today()
        due = today + timedelta(days=random.choice([3, 5, 7, 10, 14]))
        return {
            "order_id": f"cso_{secrets.token_hex(5)}",
            "order_number": f"CS-{today.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or self._person(),
            "company_name": random.choice(["Al Noor Group", "Saudi Tech Co.", "Riyadh Holdings", "Gulf Logistics", "Private Client"]),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "product_type": product_type,
            "quantity": qty,
            "paper_stock": random.choice(["300gsm Matte", "350gsm Gloss", "100gsm Offset", "80gsm Bond", "Kraft", "Recycled"]),
            "size": random.choice(["90x54mm", "A4", "A5", "DL", "Custom"]),
            "color_mode": random.choice(["Full Color 4/4", "Full Color 4/0", "2/2", "1/1", "Spot Color"]),
            "finishing": random.sample(["Matte Lamination", "Gloss Lamination", "Spot UV", "Foil Stamping", "Embossing", "Die Cut", "Rounded Corners", "None"], k=random.randint(1, 2)),
            "design_provided": random.choice([True, False]),
            "design_fee": design_fee,
            "design_notes": random.choice(["", "Use brand colors", "Logo on left", "Arabic and English", "Minimalist layout"]),
            "unit_price": unit_price,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": round(subtotal + design_fee - discount + vat, 2),
            "currency": "SAR",
            "proof_required": random.choice([True, True, False]),
            "proof_sent": random.choice([True, False]),
            "proof_approved": random.choice([True, False, None]),
            "order_date": today.isoformat(),
            "due_date": due.isoformat(),
            "days_until_due": (due - today).days,
            "delivery_method": random.choice(["Store pickup", "Delivery", "Courier"]),
            "status": status or random.choice(["inquiry", "quoted", "approved", "design", "proof", "printing", "ready", "delivered", "cancelled"]),
            "notes": random.choice(["", "Urgent order", "Use previous design", "Need VAT invoice", "Deliver to office"]),
        }
