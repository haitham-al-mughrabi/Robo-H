import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FurnitureDataGenerator:
    """
    Robot Framework library for furniture test data: products, room sets,
    custom orders, deliveries, assembly tasks, warranty claims and stock.

    Examples:
    | ${product}= | Generate Furniture Product | category="Sofas" |
    | ${order}= | Generate Furniture Custom Order | product=${product} |
    | ${claim}= | Generate Furniture Warranty Claim | product=${product} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Sofas", "Beds", "Dining Tables", "Chairs", "Wardrobes", "Desks", "TV Units", "Shelves", "Outdoor Furniture", "Mattresses"]
    STYLES = ["Modern", "Classic", "Scandinavian", "Industrial", "Traditional Arabic", "Minimalist", "Contemporary", "Rustic"]
    WOOD_TYPES = ["Oak", "Walnut", "Pine", "Teak", "Beech", "MDF", "Plywood", "Mahogany", "Ash"]
    MATERIALS = ["Solid Wood", "Engineered Wood", "Metal Frame", "Fabric Upholstery", "Leather", "Glass", "Rattan", "Marble Top"]
    COLORS = ["White", "Grey", "Beige", "Walnut Brown", "Black", "Cream", "Navy", "Olive", "Natural Wood"]
    FABRICS = ["Linen", "Velvet", "Cotton Blend", "Faux Leather", "Boucle", "Chenille", "Microfiber"]
    FINISHES = ["Matte", "Glossy", "Natural", "Distressed", "Lacquered", "Antique", "Textured"]
    ROOM_TYPES = ["Living Room", "Bedroom", "Dining Room", "Office", "Kids Room", "Outdoor", "Hotel Room", "Majlis"]
    STATUSES = ["active", "active", "active", "draft", "discontinued", "out_of_stock"]
    ORDER_STATUSES = ["pending", "confirmed", "in_production", "ready", "out_for_delivery", "delivered", "cancelled"]
    ISSUES = ["Broken leg", "Fabric tear", "Drawer stuck", "Sagging mattress", "Scratch on surface", "Missing screw", "Faulty hinge", "Wobbly frame", "Color mismatch", "Cracked glass"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "Abha", "Tabuk"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _city(city=None):
        return city or random.choice(["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "Abha", "Tabuk"])

    @keyword("Get Furniture Categories")
    def get_furniture_categories(self):
        """Returns supported furniture categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Furniture Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Wood Types")
    def get_wood_types(self):
        """Returns supported wood/material types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Wood Types |
        """
        return list(self.WOOD_TYPES)

    @keyword("Generate Furniture Product")
    def generate_furniture_product(self, name=None, category=None, style=None, price=None, stock_quantity=None):
        """Generates a furniture product with dimensions, materials, pricing and stock.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``stock_quantity`` (default ``None``): Optional stock quantity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``name``, ``category``, ``style``, ``material``, ``wood_type``, ``color``, ``finish``, ``dimensions_cm``, ``weight_kg``, ``seats``, ``assembly_required``, ``assembly_minutes``, ``cost``, ``price``, ``currency``, ``stock_quantity``, ``reserved_quantity``, ``reorder_level``, ``warranty_months``, ``country_of_origin``, ``status``, ``created_at``, ``width``, ``depth``, ``height``.

        Example:
        | ${result}= | Generate Furniture Product |
        """
        category = category or random.choice(self.CATEGORIES)
        if category not in self.CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        style = style or random.choice(self.STYLES)
        wood = random.choice(self.WOOD_TYPES)
        material = random.choice(self.MATERIALS)
        cost = round(random.uniform(200, 4500), 2)
        selling = round(float(price), 2) if price is not None else round(cost * random.uniform(1.8, 3.0), 2)
        stock = int(stock_quantity) if stock_quantity is not None else random.choice([0, 1, 3, 8, 15, 30, 75, 120])
        return {
            "product_id": f"fnt_{secrets.token_hex(4)}",
            "sku": f"FUR-{category[:3].upper()}-{random.randint(10000, 99999)}",
            "name": name or f"{style} {wood} {category[:-1] if category.endswith('s') else category}",
            "category": category,
            "style": style,
            "material": material,
            "wood_type": wood,
            "color": random.choice(self.COLORS),
            "finish": random.choice(self.FINISHES),
            "dimensions_cm": {
                "width": random.randint(40, 320),
                "depth": random.randint(35, 240),
                "height": random.randint(30, 230),
            },
            "weight_kg": round(random.uniform(4, 180), 1),
            "seats": random.choice([1, 2, 3, 4, 6, 8, 10]) if category in ("Sofas", "Chairs", "Dining Tables") else None,
            "assembly_required": random.choice([True, True, False]),
            "assembly_minutes": random.randint(15, 120) if random.random() < 0.8 else 0,
            "cost": cost,
            "price": selling,
            "currency": "SAR",
            "stock_quantity": stock,
            "reserved_quantity": min(stock, random.randint(0, max(1, stock // 3))) if stock else 0,
            "reorder_level": random.choice([3, 5, 10, 15]),
            "warranty_months": random.choice([12, 24, 36, 60]),
            "country_of_origin": random.choice(["Saudi Arabia", "Turkey", "Italy", "China", "Poland", "Malaysia", "UAE"]),
            "status": "out_of_stock" if stock == 0 else random.choice(self.STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Furniture Custom Order")
    def generate_furniture_custom_order(self, customer_name=None, product=None, city=None, quantity=None, status=None):
        """Generates a custom/special-order furniture order with deposit and delivery date.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``city`` (default ``None``): Optional city name override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``city``, ``delivery_address``, ``product_id``, ``product_name``, ``quantity``, ``unit_price``, ``customization``, ``customization_fee``, ``fabric``, ``color``, ``finish``, ``custom_dimensions_cm``, ``subtotal``, ``delivery_fee``, ``vat``, ``total``, ``currency``, ``deposit_paid``, ``balance_due``, ``payment_status``, ``order_date``, ``production_start_date``, ``expected_delivery_date``, ``production_days``, ``status``, ``sales_rep``, ``notes``, ``created_at``, ``width``, ``depth``, ``height``.

        Example:
        | ${result}= | Generate Furniture Custom Order |
        """
        product = product or self.generate_furniture_product()
        qty = int(quantity) if quantity is not None else random.randint(1, 3)
        city = self._city(city)
        unit_price = float(product.get("price", 1500))
        custom_upholstery = random.choice(["Fabric upgrade", "Premium leather", "Custom size", "Color change", "Solid wood upgrade", "No customization"])
        customization_fee = 0.0 if custom_upholstery == "No customization" else round(random.uniform(150, 1800), 2)
        subtotal = round((unit_price + customization_fee) * qty, 2)
        delivery_fee = random.choice([0.0, 0.0, 50.0, 100.0, 250.0])
        vat = round((subtotal + delivery_fee) * 0.15, 2)
        total = round(subtotal + delivery_fee + vat, 2)
        deposit = round(total * random.choice([0.2, 0.3, 0.5]), 2)
        now = self._now()
        production_days = random.randint(7, 60)
        return {
            "order_id": f"ford_{secrets.token_hex(5)}",
            "order_number": f"SO-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Ghamdi'])}",
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "delivery_address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street', 'Corniche Road'])}, Building {random.randint(1000, 9999)}",
            "product_id": product.get("product_id"),
            "product_name": product.get("name"),
            "quantity": qty,
            "unit_price": unit_price,
            "customization": custom_upholstery,
            "customization_fee": customization_fee,
            "fabric": random.choice(self.FABRICS),
            "color": random.choice(self.COLORS),
            "finish": random.choice(self.FINISHES),
            "custom_dimensions_cm": {"width": random.randint(80, 320), "depth": random.randint(60, 220), "height": random.randint(50, 220)},
            "subtotal": subtotal,
            "delivery_fee": delivery_fee,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "payment_status": random.choice(["deposit_paid", "deposit_paid", "paid_in_full", "unpaid"]),
            "order_date": now.date().isoformat(),
            "production_start_date": (now.date() + timedelta(days=random.randint(1, 3))).isoformat(),
            "expected_delivery_date": (now.date() + timedelta(days=production_days)).isoformat(),
            "production_days": production_days,
            "status": status or random.choice(self.ORDER_STATUSES),
            "sales_rep": f"rep_{secrets.token_hex(3)}",
            "notes": random.choice(["", "Customer to confirm fabric sample", "Deliver after 6 PM", "Requires assembly", "Gift wrapping requested"]),
            "created_at": self._iso(now),
        }

    @keyword("Generate Room Set")
    def generate_room_set(self, room_type=None, style=None, pieces_count=None):
        """Generates a furniture room set with piece list and package pricing.

        Arguments:
        - ``room_type`` (default ``None``): Optional room type override; a realistic value is chosen when omitted.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``pieces_count`` (default ``None``): Optional number of pieces items; randomized when omitted.

        Returns:
        Dictionary with keys: ``set_id``, ``name``, ``room_type``, ``style``, ``pieces``, ``pieces_count``, ``total_pieces``, ``subtotal``, ``discount``, ``price_before_vat``, ``vat``, ``total``, ``currency``, ``available``, ``lead_time_days``, ``warranty_months``, ``created_at``.

        Example:
        | ${result}= | Generate Room Set |
        """
        room_type = room_type or random.choice(self.ROOM_TYPES)
        if room_type not in self.ROOM_TYPES:
            room_type = random.choice(self.ROOM_TYPES)
        style = style or random.choice(self.STYLES)
        count = int(pieces_count) if pieces_count is not None else random.randint(3, 7)
        pieces = []
        total = 0.0
        for index in range(count):
            product = self.generate_furniture_product(style=style)
            pieces.append({
                "sequence": index + 1,
                "product_id": product["product_id"],
                "name": product["name"],
                "category": product["category"],
                "price": product["price"],
                "quantity": 1 if product["category"] not in ("Chairs", "Dining Tables") else random.choice([1, 2, 4, 6]),
            })
            total += product["price"] * pieces[-1]["quantity"]
        discount = round(total * random.choice([0.0, 0.05, 0.1, 0.15]), 2)
        subtotal = round(total - discount, 2)
        vat = round(subtotal * 0.15, 2)
        return {
            "set_id": f"set_{secrets.token_hex(4)}",
            "name": f"{style} {room_type} Set",
            "room_type": room_type,
            "style": style,
            "pieces": pieces,
            "pieces_count": len(pieces),
            "total_pieces": sum(piece["quantity"] for piece in pieces),
            "subtotal": round(total, 2),
            "discount": discount,
            "price_before_vat": subtotal,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "available": random.choice([True, True, True, False]),
            "lead_time_days": random.choice([0, 2, 5, 10, 21, 45]),
            "warranty_months": random.choice([12, 24, 36]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Furniture Delivery Schedule")
    def generate_furniture_delivery_schedule(self, order=None, city=None, status=None):
        """Generates a furniture delivery schedule with crew, vehicle and time window.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_number``, ``order_id``, ``order_number``, ``customer_name``, ``contact_phone``, ``city``, ``delivery_address``, ``delivery_date``, ``window_start``, ``window_end``, ``window_hours``, ``crew_size``, ``crew_lead``, ``vehicle``, ``assembly_included``, ``floor``, ``elevator_available``, ``items_count``, ``status``, ``delivery_fee``, ``currency``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Furniture Delivery Schedule |
        """
        order = order or self.generate_furniture_custom_order()
        city = self._city(city or order.get("city"))
        delivery_day = date.today() + timedelta(days=random.randint(0, 20))
        start_hour = random.randint(8, 17)
        window = random.choice([2, 3, 4])
        return {
            "delivery_id": f"fdl_{secrets.token_hex(4)}",
            "delivery_number": f"DLV-{random.randint(100000, 999999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "customer_name": order.get("customer_name"),
            "contact_phone": order.get("customer_phone"),
            "city": city,
            "delivery_address": order.get("delivery_address"),
            "delivery_date": delivery_day.isoformat(),
            "window_start": f"{start_hour:02d}:00",
            "window_end": f"{start_hour + window:02d}:00",
            "window_hours": window,
            "crew_size": random.randint(2, 5),
            "crew_lead": f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal'])} {random.choice(['Al-Harbi', 'Al-Qahtani'])}",
            "vehicle": random.choice(["Truck 1", "Truck 2", "Van 1", "Pickup 2", "Container 3"]),
            "assembly_included": bool(order.get("customization") and random.choice([True, False])) or random.choice([True, True, False]),
            "floor": random.randint(0, 12),
            "elevator_available": random.choice([True, True, False]),
            "items_count": random.randint(1, 12),
            "status": status or random.choice(["scheduled", "scheduled", "loaded", "in_transit", "delivered", "rescheduled", "failed"]),
            "delivery_fee": float(order.get("delivery_fee", 0)),
            "currency": "SAR",
            "notes": random.choice(["", "Call before arrival", "Use service elevator", "Remove shoes", "Fragile glass items"]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Furniture Assembly Task")
    def generate_furniture_assembly_task(self, order=None, delivery=None, technician=None):
        """Generates a furniture assembly task with schedule, duration and missing parts.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``delivery`` (default ``None``): Optional delivery value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.

        Returns:
        Dictionary with keys: ``task_id``, ``task_number``, ``order_id``, ``delivery_id``, ``customer_name``, ``items``, ``items_count``, ``technician``, ``scheduled_at``, ``estimated_minutes``, ``started_at``, ``completed_at``, ``tools_required``, ``missing_parts``, ``completion_percent``, ``quality_check_passed``, ``customer_signature``, ``status``, ``currency``, ``service_fee``.

        Example:
        | ${result}= | Generate Furniture Assembly Task |
        """
        order = order or self.generate_furniture_custom_order()
        delivery = delivery or self.generate_furniture_delivery_schedule(order)
        scheduled = self._now() + timedelta(hours=random.randint(1, 48))
        duration = random.randint(20, 180)
        missing_parts = random.choice([[], [], ["Screw pack"], ["Allen key"], ["Leg bracket"], ["Drawer rail", "Screw pack"]])
        return {
            "task_id": f"asm_{secrets.token_hex(4)}",
            "task_number": f"ASM-{random.randint(100000, 999999)}",
            "order_id": order.get("order_id"),
            "delivery_id": delivery.get("delivery_id"),
            "customer_name": order.get("customer_name"),
            "items": order.get("product_name") or "Furniture items",
            "items_count": delivery.get("items_count", 1),
            "technician": technician or f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal'])} {random.choice(['Al-Harbi', 'Al-Qahtani'])}",
            "scheduled_at": self._iso(scheduled),
            "estimated_minutes": duration,
            "started_at": self._iso(scheduled) if random.random() < 0.5 else None,
            "completed_at": self._iso(scheduled + timedelta(minutes=duration)) if random.random() < 0.4 else None,
            "tools_required": random.sample(["Screwdriver", "Hex key", "Drill", "Hammer", "Level", "Wrench"], k=random.randint(1, 4)),
            "missing_parts": missing_parts,
            "completion_percent": random.choice([0, 0, 25, 50, 75, 100]),
            "quality_check_passed": random.choice([True, True, None]),
            "customer_signature": random.choice([True, False]),
            "status": random.choice(["scheduled", "in_progress", "completed", "completed", "parts_pending", "cancelled"]),
            "currency": "SAR",
            "service_fee": round(random.uniform(0, 400), 2),
        }

    @keyword("Generate Furniture Warranty Claim")
    def generate_furniture_warranty_claim(self, order=None, product=None, issue=None, status=None):
        """Generates a furniture warranty claim with coverage, resolution and dates.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``issue`` (default ``None``): Optional issue description override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``claim_id``, ``claim_number``, ``order_id``, ``order_number``, ``product_id``, ``product_name``, ``customer_name``, ``issue``, ``description``, ``purchase_date``, ``warranty_months``, ``warranty_expiry_date``, ``in_warranty``, ``coverage``, ``resolution``, ``repair_cost``, ``customer_charge``, ``currency``, ``status``, ``filed_at``, ``resolved_at``, ``technician``.

        Example:
        | ${result}= | Generate Furniture Warranty Claim |
        """
        product = product or self.generate_furniture_product()
        order = order or self.generate_furniture_custom_order(product=product)
        issue = issue or random.choice(self.ISSUES)
        purchase = date.today() - timedelta(days=random.randint(10, 900))
        warranty_months = int(product.get("warranty_months", 24))
        expiry = purchase + timedelta(days=warranty_months * 30)
        in_warranty = expiry >= date.today()
        resolution = random.choice(["Repair", "Replacement", "Refund", "Spare part sent", "Rejected - misuse", "Pending inspection"])
        return {
            "claim_id": f"wcl_{secrets.token_hex(4)}",
            "claim_number": f"WC-{random.randint(100000, 999999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "product_id": product.get("product_id"),
            "product_name": product.get("name"),
            "customer_name": order.get("customer_name"),
            "issue": issue,
            "description": f"Customer reported {issue.lower()} for {product.get('name')}",
            "purchase_date": purchase.isoformat(),
            "warranty_months": warranty_months,
            "warranty_expiry_date": expiry.isoformat(),
            "in_warranty": in_warranty,
            "coverage": random.choice(["Full", "Parts only", "Labor only", "Limited", "No coverage"]) if in_warranty else "No coverage",
            "resolution": resolution,
            "repair_cost": round(random.uniform(0, 900), 2),
            "customer_charge": 0.0 if in_warranty and resolution in ("Repair", "Replacement") else round(random.uniform(0, 900), 2),
            "currency": "SAR",
            "status": status or random.choice(["submitted", "inspection_scheduled", "approved", "rejected", "repaired", "replaced", "closed"]),
            "filed_at": self._iso(self._now() - timedelta(days=random.randint(0, 45))),
            "resolved_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))) if random.random() < 0.5 else None,
            "technician": f"tech_{secrets.token_hex(3)}",
        }

    @keyword("Generate Furniture Stock Record")
    def generate_furniture_stock_record(self, product=None, warehouse=None, city=None):
        """Generates a warehouse stock record with locations, quantities and reorder status.

        Arguments:
        - ``product`` (default ``None``): Optional recycled commodity product override.
        - ``warehouse`` (default ``None``): Optional warehouse value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``stock_id``, ``product_id``, ``sku``, ``product_name``, ``warehouse``, ``city``, ``zone``, ``aisle``, ``bin``, ``quantity``, ``reserved_quantity``, ``available_quantity``, ``damaged_quantity``, ``reorder_level``, ``reorder_needed``, ``last_counted_at``, ``status``, ``updated_at``.

        Example:
        | ${result}= | Generate Furniture Stock Record |
        """
        product = product or self.generate_furniture_product()
        city = self._city(city)
        quantity = int(product.get("stock_quantity", random.randint(0, 100)))
        reserved = int(product.get("reserved_quantity", 0))
        available = max(0, quantity - reserved)
        reorder = int(product.get("reorder_level", 5))
        return {
            "stock_id": f"stk_{secrets.token_hex(4)}",
            "product_id": product.get("product_id"),
            "sku": product.get("sku"),
            "product_name": product.get("name"),
            "warehouse": warehouse or f"{city} Warehouse {random.randint(1, 3)}",
            "city": city,
            "zone": random.choice(["A", "B", "C", "D", "E"]),
            "aisle": f"{random.choice(['A', 'B', 'C'])}{random.randint(1, 20)}",
            "bin": f"{random.randint(1, 8)}-{random.randint(1, 30)}",
            "quantity": quantity,
            "reserved_quantity": reserved,
            "available_quantity": available,
            "damaged_quantity": random.randint(0, max(0, quantity // 20)),
            "reorder_level": reorder,
            "reorder_needed": available <= reorder,
            "last_counted_at": (date.today() - timedelta(days=random.randint(0, 90))).isoformat(),
            "status": random.choice(["in_stock", "in_stock", "low_stock", "out_of_stock", "damaged"]),
            "updated_at": self._iso(self._now()),
        }
