import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class LeathercraftStudioDataGenerator:
    """
    Robot Framework library for leathercraft studio test data: studios, artisans,
    leather hides, finished pieces, classes, tool rentals, commissions, material
    orders, memberships and invoices.

    All generators are dynamic, related records share IDs and every keyword
    accepts optional explicit values plus an ``overrides`` dictionary.

    Examples:
    | ${studio}= | Generate Leathercraft Studio | city=Riyadh |
    | ${hide}= | Generate Leather Hide | leather_type="Full-grain" |
    | ${piece}= | Generate Leathercraft Piece | product_type=Wallet |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PRODUCT_TYPES = ["Wallet", "Belt", "Bag", "Notebook Cover", "Keychain", "Watch Strap", "Card Holder", "Journal", "Holster", "Saddle", "Shoes", "Hat", "Laptop Sleeve", "Passport Holder"]
    TECHNIQUES = ["Hand-stitched", "Tooled", "Carved", "Stamped", "Dyed", "Laser-cut", "Wet-molded", "Braided", "Painted", "Burnished"]
    LEATHER_TYPES = ["Vegetable-tanned", "Chrome-tanned", "Full-grain", "Top-grain", "Suede", "Exotic", "Bridle", "Oiled"]
    COLORS = ["Tan", "Cognac", "Dark Brown", "Black", "Oxblood", "Olive", "Natural", "Navy", "Burgundy", "Cream"]
    TOOL_SETS = ["Basic Stitching Kit", "Tooling Stamp Set", "Edge Beveler Set", "Awl & Punch Set", "Rotary Punch Set", "Leather Mallet", "Airbrush Kit", "Full Workshop Kit"]
    CLASS_TYPES = ["Beginner Wallet", "Belt Making", "Hand Stitching", "Tooling & Carving", "Bag Making", "Leather Dyeing", "Kids Leathercraft", "Advanced Saddlery"]
    MEMBERSHIP_TIERS = {"Workshop": 299.0, "Artisan": 599.0, "Master": 1099.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "AlUla", "Makkah", "Madinah", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    STUDIO_NAMES = ["Atelier Cuir", "Desert Leather Studio", "Casa Leather", "The Leather Bench", "Saddle & Stitch", "Rawhide Atelier", "Crafted Hide", "Riyadh Leather Lab"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(LeathercraftStudioDataGenerator.FIRST_NAMES)} {random.choice(LeathercraftStudioDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Leather Product Types")
    def get_leather_product_types(self):
        """Returns supported leather product types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Leather Product Types |
        """
        return list(self.PRODUCT_TYPES)

    @keyword("Get Leather Techniques")
    def get_leather_techniques(self):
        """Returns supported leathercraft techniques.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Leather Techniques |
        """
        return list(self.TECHNIQUES)

    @keyword("Generate Leathercraft Studio")
    def generate_leathercraft_studio(self, name=None, city=None, status=None, overrides=None):
        """Generates a leathercraft studio with workbenches, tools, classes and services.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``studio_id``, ``studio_code``, ``name``, ``owner_name``, ``studio_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``workbenches``, ``max_students_per_class``, ``leather_stock_hides``, ``tool_sets_count``, ``class_types``, ``techniques``, ``leather_types``, ``leather_sales``, ``custom_commissions``, ``repair_service``, ``workshop_rental_hourly``, ``monthly_membership``, ``gallery_shop``, ``classes_per_week``, ``staff_count``, ``opening_hours``, ``parking_spaces``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Leathercraft Studio |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.STUDIO_NAMES)} {city}"
        benches = random.randint(2, 16)
        record = {
            "studio_id": f"lcs_{secrets.token_hex(4)}",
            "studio_code": f"LCS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "studio_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"craft_{secrets.token_hex(3)}@leatherstudio.example.sa",
            "website": f"https://www.leather_{secrets.token_hex(2)}.example.sa",
            "workbenches": benches,
            "max_students_per_class": random.choice([4, 6, 8, 10, 12]),
            "leather_stock_hides": random.randint(20, 250),
            "tool_sets_count": random.randint(3, 20),
            "class_types": random.sample(self.CLASS_TYPES, k=random.randint(3, 7)),
            "techniques": random.sample(self.TECHNIQUES, k=random.randint(3, 7)),
            "leather_types": random.sample(self.LEATHER_TYPES, k=random.randint(2, 5)),
            "leather_sales": random.choice([True, True, False]),
            "custom_commissions": True,
            "repair_service": random.choice([True, True, False]),
            "workshop_rental_hourly": round(random.uniform(80, 250), 2),
            "monthly_membership": self.MEMBERSHIP_TIERS["Artisan"],
            "gallery_shop": random.choice([True, True, False]),
            "classes_per_week": random.randint(2, 18),
            "staff_count": random.randint(2, 18),
            "opening_hours": random.choice(["09:00-18:00", "10:00-20:00", "12:00-21:00", "09:00-17:00"]),
            "parking_spaces": random.randint(4, 40),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "reviews_count": random.randint(5, 1200),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Weekend workshops", "Custom orders welcome", "Leather supplies sold", "Tool rental available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Leathercraft Artisan")
    def generate_leathercraft_artisan(self, studio=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a leathercraft artisan/instructor profile with specialty and experience.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``artisan_id``, ``artisan_code``, ``studio_id``, ``studio_name``, ``name``, ``email``, ``phone``, ``specialty``, ``product_focus``, ``experience_years``, ``training_background``, ``classes_taught``, ``pieces_created``, ``commissions_accepted``, ``studio_resident``, ``awards_count``, ``rating``, ``studio``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Leathercraft Artisan |
        """
        studio = studio or self.generate_leathercraft_studio()
        name = name or self._person()
        record = {
            "artisan_id": f"lca_{secrets.token_hex(4)}",
            "artisan_code": f"ART-{random.randint(10000, 99999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@leathercraft.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(self.TECHNIQUES),
            "product_focus": random.sample(self.PRODUCT_TYPES, k=random.randint(2, 5)),
            "experience_years": random.randint(1, 25),
            "training_background": random.choice(["Apprenticeship", "Design Degree", "Family workshop", "International masterclass", "Self-taught"]),
            "classes_taught": random.randint(0, 700),
            "pieces_created": random.randint(20, 4000),
            "commissions_accepted": random.choice([True, True, False]),
            "studio_resident": random.choice([True, True, False]),
            "awards_count": random.randint(0, 10),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "studio": studio,
            "status": status or random.choice(["active", "active", "active", "teaching", "on_leave", "inactive"]),
            "notes": random.choice(["", "Specializes in hand stitching", "Teaches beginner classes", "Custom saddle maker"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Leather Hide")
    def generate_leather_hide(self, studio=None, leather_type=None, animal=None, area_sqft=None, status=None, overrides=None):
        """Generates a leather hide record with type, animal, size, color and cost.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``leather_type`` (default ``None``): Optional leather type override; a realistic value is chosen when omitted.
        - ``animal`` (default ``None``): Optional animal value; the default or a generated value is used when omitted.
        - ``area_sqft`` (default ``None``): Optional area sqft value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``hide_id``, ``hide_code``, ``studio_id``, ``studio_name``, ``leather_type``, ``animal``, ``color``, ``tannery``, ``thickness_mm``, ``area_sqft``, ``weight_kg``, ``cost_per_sqft``, ``total_cost``, ``supplier``, ``order_date``, ``remaining_sqft``, ``condition``, ``organic``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Leather Hide |
        """
        studio = studio or self.generate_leathercraft_studio()
        leather_type = leather_type or random.choice(self.LEATHER_TYPES)
        animal = animal or random.choice(["Cow", "Goat", "Sheep", "Camel", "Buffalo", "Exotic"])
        area = float(area_sqft) if area_sqft is not None else round(random.uniform(8, 28), 1)
        cost_per_sqft = round(random.uniform(25, 180), 2)
        record = {
            "hide_id": f"lch_{secrets.token_hex(4)}",
            "hide_code": f"HIDE-{random.randint(1000, 9999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "leather_type": leather_type,
            "animal": animal,
            "color": random.choice(self.COLORS),
            "tannery": random.choice(["Al Sharq Tannery", "Desert Tanning Co", "Heritage Leather", "Atlas Tannery", "Local Craft Tannery"]),
            "thickness_mm": round(random.uniform(0.8, 4.5), 1),
            "area_sqft": area,
            "weight_kg": round(area * random.uniform(0.18, 0.45), 2),
            "cost_per_sqft": cost_per_sqft,
            "total_cost": round(area * cost_per_sqft, 2),
            "supplier": random.choice(["Al Noor Leather", "Gulf Hides", "Raw Materials Co", "Atelier Imports"]),
            "order_date": (self._now().date() - timedelta(days=random.randint(1, 180))).isoformat(),
            "remaining_sqft": round(area * random.uniform(0.2, 1.0), 1),
            "condition": random.choice(["New", "Good", "Good", "Scratched", "Dye lot mismatch"]),
            "organic": random.choice([True, False]),
            "studio": studio,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "in_stock", "reserved", "used", "low_stock", "damaged"]),
            "notes": random.choice(["", "Soft temper", "Great for tooling", "Limited stock", "Best for belts"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Leathercraft Piece")
    def generate_leathercraft_piece(self, studio=None, artisan=None, product_type=None, technique=None, leather=None, status=None, overrides=None):
        """Generates a finished leather piece with dimensions, labor, price and stock.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``artisan`` (default ``None``): Optional artisan value; the default or a generated value is used when omitted.
        - ``product_type`` (default ``None``): Optional product type override; a realistic value is chosen when omitted.
        - ``technique`` (default ``None``): Optional technique value; the default or a generated value is used when omitted.
        - ``leather`` (default ``None``): Optional leather value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``piece_id``, ``piece_code``, ``studio_id``, ``studio_name``, ``artisan_id``, ``artisan_name``, ``leather_id``, ``leather_type``, ``product_type``, ``technique``, ``color``, ``stitch_type``, ``stitch_count``, ``hardware``, ``length_cm``, ``width_cm``, ``height_cm``, ``weight_grams``, ``hours_spent``, ``labor_cost``, ``material_cost``, ``price``, ``cost``, ``edition``, ``signed``, ``stock_quantity``, ``created_at``, ``studio``, ``artisan``, ``leather``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Leathercraft Piece |
        """
        studio = studio or self.generate_leathercraft_studio()
        artisan = artisan or self.generate_leathercraft_artisan(studio=studio)
        leather = leather or self.generate_leather_hide(studio=studio)
        product_type = product_type or random.choice(self.PRODUCT_TYPES)
        technique = technique or random.choice(self.TECHNIQUES)
        hours = round(random.uniform(1, 24), 1)
        labor_rate = round(random.uniform(40, 150), 2)
        material_cost = round(float(leather.get("cost_per_sqft", 80.0)) * random.uniform(0.5, 3.5), 2)
        price = round((material_cost + hours * labor_rate) * random.uniform(1.6, 2.6), 2)
        record = {
            "piece_id": f"lcp_{secrets.token_hex(4)}",
            "piece_code": f"LP-{product_type[:3].upper()}-{random.randint(1000, 9999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "artisan_id": artisan.get("artisan_id"),
            "artisan_name": artisan.get("name"),
            "leather_id": leather.get("hide_id"),
            "leather_type": leather.get("leather_type"),
            "product_type": product_type,
            "technique": technique,
            "color": leather.get("color", random.choice(self.COLORS)),
            "stitch_type": random.choice(["Saddle stitch", "Machine stitch", "Double needle", "Cross stitch", "Whip stitch"]),
            "stitch_count": random.randint(40, 400),
            "hardware": random.sample(["Brass buckle", "Snap button", "D-ring", "Zipper", "Magnetic clasp", "Rivets", "None"], k=random.randint(1, 3)),
            "length_cm": round(random.uniform(6, 45), 1),
            "width_cm": round(random.uniform(4, 35), 1),
            "height_cm": round(random.uniform(0.5, 25), 1),
            "weight_grams": round(random.uniform(50, 2500), 1),
            "hours_spent": hours,
            "labor_cost": round(hours * labor_rate, 2),
            "material_cost": material_cost,
            "price": price,
            "cost": round(material_cost + hours * labor_rate, 2),
            "edition": f"{random.randint(1, 10)}/{random.randint(10, 25)}" if random.choice([True, False]) else "One-off",
            "signed": random.choice([True, True, False]),
            "stock_quantity": random.randint(0, 10),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 240))),
            "studio": studio,
            "artisan": artisan,
            "leather": leather,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "for_sale", "sold", "commissioned", "on_display", "reserved"]),
            "notes": random.choice(["", "Hand tooled", "Custom monogram", "Signature piece", "Made to order"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Leathercraft Class")
    def generate_leathercraft_class(self, studio=None, instructor=None, class_type=None, capacity=None, start_date=None, hours=None, status=None, overrides=None):
        """Generates a leathercraft class with schedule, seats, materials and fee totals.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``class_type`` (default ``None``): Optional class type override; a realistic value is chosen when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``studio_id``, ``studio_name``, ``instructor_id``, ``instructor_name``, ``class_type``, ``technique``, ``project``, ``date``, ``start_time``, ``duration_hours``, ``capacity``, ``enrolled_count``, ``seats_available``, ``fee``, ``materials_fee``, ``total_price``, ``materials_included``, ``tools_included``, ``age_min``, ``language``, ``studio``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Leathercraft Class |
        """
        studio = studio or self.generate_leathercraft_studio()
        instructor = instructor or self.generate_leathercraft_artisan(studio=studio)
        class_type = class_type or random.choice(self.CLASS_TYPES)
        cap = int(capacity) if capacity is not None else int(studio.get("max_students_per_class", 8) or 8)
        duration = float(hours) if hours is not None else random.choice([2, 2.5, 3, 4, 6])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        fee = round(random.uniform(120, 600), 2)
        materials = round(random.uniform(30, 180), 2)
        total_fee = round(fee + materials, 2)
        enrolled = random.randint(0, cap)
        record = {
            "class_id": f"lcc_{secrets.token_hex(4)}",
            "class_code": f"CLS-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "instructor_id": instructor.get("artisan_id"),
            "instructor_name": instructor.get("name"),
            "class_type": class_type,
            "technique": random.choice(self.TECHNIQUES),
            "project": random.choice(self.PRODUCT_TYPES),
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "13:00", "16:00", "18:00"]),
            "duration_hours": duration,
            "capacity": cap,
            "enrolled_count": enrolled,
            "seats_available": cap - enrolled,
            "fee": fee,
            "materials_fee": materials,
            "total_price": total_fee,
            "materials_included": True,
            "tools_included": random.choice([True, True, False]),
            "age_min": random.choice([12, 14, 16, 18]),
            "language": random.choice(["Arabic", "English", "Bilingual"]),
            "studio": studio,
            "instructor": instructor,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Beginner friendly", "Take home a finished piece", "All materials provided", "Wear old clothes"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Leather Tool Rental")
    def generate_leather_tool_rental(self, studio=None, artisan=None, tool_set=None, days=None, start_date=None, status=None, overrides=None):
        """Generates a tool rental with daily rate, deposit, duration and reconciled total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``artisan`` (default ``None``): Optional artisan value; the default or a generated value is used when omitted.
        - ``tool_set`` (default ``None``): Optional tool set value; the default or a generated value is used when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``studio_id``, ``studio_name``, ``artisan_id``, ``artisan_name``, ``tool_set``, ``tool_count``, ``date``, ``days``, ``daily_rate``, ``subtotal``, ``deposit``, ``resident_discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``return_date``, ``condition_out``, ``returned``, ``late_fee``, ``studio``, ``artisan``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Leather Tool Rental |
        """
        studio = studio or self.generate_leathercraft_studio()
        artisan = artisan or self.generate_leathercraft_artisan(studio=studio)
        tool_set = tool_set or random.choice(self.TOOL_SETS)
        duration = int(days) if days is not None else random.choice([1, 2, 3, 5, 7])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        daily_rate = round(random.uniform(40, 160), 2)
        subtotal = round(daily_rate * duration, 2)
        deposit = round(random.uniform(100, 600), 2)
        discount_pct = 15 if artisan.get("studio_resident") else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        record = {
            "rental_id": f"lcr_{secrets.token_hex(4)}",
            "rental_code": f"RENT-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "artisan_id": artisan.get("artisan_id"),
            "artisan_name": artisan.get("name"),
            "tool_set": tool_set,
            "tool_count": random.randint(3, 20),
            "date": day.isoformat(),
            "days": duration,
            "daily_rate": daily_rate,
            "subtotal": subtotal,
            "deposit": deposit,
            "resident_discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": total,
            "return_date": (day + timedelta(days=duration)).isoformat(),
            "condition_out": random.choice(["Excellent", "Good", "Good", "Used"]),
            "returned": random.choice([False, False, True]),
            "late_fee": 0.0,
            "studio": studio,
            "artisan": artisan,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["requested", "confirmed", "confirmed", "picked_up", "returned", "late", "cancelled"]),
            "notes": random.choice(["", "ID held until return", "Tool check before leaving", "Deposit refundable"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Leathercraft Commission")
    def generate_leathercraft_commission(self, studio=None, artisan=None, customer_name=None, product_type=None, budget=None, status=None, overrides=None):
        """Generates a custom leather commission with budget, deposit, progress and due date.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``artisan`` (default ``None``): Optional artisan value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``product_type`` (default ``None``): Optional product type override; a realistic value is chosen when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``commission_id``, ``commission_code``, ``studio_id``, ``studio_name``, ``artisan_id``, ``artisan_name``, ``customer_name``, ``customer_phone``, ``product_type``, ``technique``, ``leather_type``, ``color``, ``monogram``, ``brief``, ``total_price``, ``deposit_percent``, ``deposit_amount``, ``balance_due``, ``start_date``, ``due_date``, ``progress_percent``, ``revisions_included``, ``delivery_method``, ``studio``, ``artisan``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Leathercraft Commission |
        """
        studio = studio or self.generate_leathercraft_studio()
        artisan = artisan or self.generate_leathercraft_artisan(studio=studio)
        product_type = product_type or random.choice(self.PRODUCT_TYPES)
        total = round(float(budget) if budget is not None else random.uniform(300, 8000), 2)
        deposit_pct = random.choice([30, 40, 50])
        deposit = round(total * deposit_pct / 100.0, 2)
        start = self._now().date()
        progress = random.choice([0, 10, 25, 40, 60, 80, 100])
        record = {
            "commission_id": f"lcx_{secrets.token_hex(4)}",
            "commission_code": f"COM-{random.randint(10000, 99999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "artisan_id": artisan.get("artisan_id"),
            "artisan_name": artisan.get("name"),
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "product_type": product_type,
            "technique": random.choice(self.TECHNIQUES),
            "leather_type": random.choice(self.LEATHER_TYPES),
            "color": random.choice(self.COLORS),
            "monogram": random.choice(["", "Customer initials", "Arabic name", "Date stamp", "Logo stamp"]),
            "brief": random.choice(["Custom briefcase", "Personalized wallet", "Luxury belt set", "Corporate gift order", "Custom saddle"]),
            "total_price": total,
            "deposit_percent": deposit_pct,
            "deposit_amount": deposit,
            "balance_due": round(total - deposit, 2),
            "start_date": start.isoformat(),
            "due_date": (start + timedelta(days=random.randint(7, 60))).isoformat(),
            "progress_percent": progress,
            "revisions_included": random.choice([1, 2, 3]),
            "delivery_method": random.choice(["Studio pickup", "Courier", "Gift wrapping"]),
            "studio": studio,
            "artisan": artisan,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["inquiry", "quoted", "deposit_paid", "in_progress", "ready", "delivered", "cancelled"]),
            "notes": random.choice(["", "Customer approved leather sample", "Rush order", "Gift wrapping requested", "Final payment due on delivery"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Leather Material Order")
    def generate_leather_material_order(self, studio=None, supplier_name=None, hides=None, days_from_now=None, status=None, overrides=None):
        """Generates a leather material order with hides, area, cost and delivery dates.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``supplier_name`` (default ``None``): Optional supplier name override; a realistic value is chosen when omitted.
        - ``hides`` (default ``None``): Optional hides value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``material_order_id``, ``order_code``, ``studio_id``, ``studio_name``, ``supplier_name``, ``order_date``, ``expected_delivery_date``, ``hides_count``, ``total_area_sqft``, ``leather_types``, ``colors``, ``subtotal``, ``shipping_cost``, ``vat_amount``, ``total``, ``payment_method``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Leather Material Order |
        """
        studio = studio or self.generate_leathercraft_studio()
        supplier = supplier_name or random.choice(["Al Noor Leather", "Gulf Hides", "Atlas Tannery", "Heritage Leather", "Raw Materials Co"])
        hide_count = int(hides) if hides is not None else random.randint(1, 20)
        day = self._date_from_days(days_from_now)
        avg_cost = round(random.uniform(300, 2400), 2)
        subtotal = round(avg_cost * hide_count, 2)
        shipping = round(random.uniform(50, 350), 2)
        vat = round((subtotal + shipping) * 0.15, 2)
        record = {
            "material_order_id": f"lco_{secrets.token_hex(4)}",
            "order_code": f"PO-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "supplier_name": supplier,
            "order_date": self._now().date().isoformat(),
            "expected_delivery_date": day.isoformat(),
            "hides_count": hide_count,
            "total_area_sqft": round(hide_count * random.uniform(10, 24), 1),
            "leather_types": random.sample(self.LEATHER_TYPES, k=random.randint(1, 3)),
            "colors": random.sample(self.COLORS, k=random.randint(1, 4)),
            "subtotal": subtotal,
            "shipping_cost": shipping,
            "vat_amount": vat,
            "total": round(subtotal + shipping + vat, 2),
            "payment_method": random.choice(["Bank Transfer", "Card", "Cash on Delivery", "Credit Terms"]),
            "studio": studio,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["requested", "confirmed", "in_transit", "received", "received", "partial", "delayed", "cancelled"]),
            "notes": random.choice(["", "Check dye lot", "Fragile shipment", "Rush order", "Inspect hides on delivery"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Leather Studio Membership")
    def generate_leather_studio_membership(self, studio=None, artisan=None, tier=None, months=None, status=None, overrides=None):
        """Generates a studio membership with tier, fees, benefits and validity dates.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``artisan`` (default ``None``): Optional artisan value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``studio_id``, ``studio_name``, ``artisan_id``, ``artisan_name``, ``tier``, ``months``, ``monthly_fee``, ``total_fee``, ``discount_percent``, ``included_bench_hours``, ``tool_library_access``, ``leather_discount_percent``, ``start_date``, ``end_date``, ``auto_renew``, ``studio``, ``artisan``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Leather Studio Membership |
        """
        studio = studio or self.generate_leathercraft_studio()
        artisan = artisan or self.generate_leathercraft_artisan(studio=studio)
        tier = tier if tier in self.MEMBERSHIP_TIERS else random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([1, 3, 6, 12])
        monthly = self.MEMBERSHIP_TIERS[tier]
        total = round(monthly * duration, 2)
        start = self._now().date()
        record = {
            "membership_id": f"lcm_{secrets.token_hex(4)}",
            "membership_number": f"LCSM-{random.randint(100000, 999999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "artisan_id": artisan.get("artisan_id"),
            "artisan_name": artisan.get("name"),
            "tier": tier,
            "months": duration,
            "monthly_fee": monthly,
            "total_fee": total,
            "discount_percent": {"Workshop": 10, "Artisan": 15, "Master": 25}.get(tier, 10),
            "included_bench_hours": {"Workshop": 8, "Artisan": 20, "Master": 50}.get(tier, 8),
            "tool_library_access": True,
            "leather_discount_percent": {"Workshop": 5, "Artisan": 10, "Master": 15}.get(tier, 5),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration * 30)).isoformat(),
            "auto_renew": random.choice([True, True, False]),
            "studio": studio,
            "artisan": artisan,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Workshop access included", "Storage locker assigned", "Priority class booking"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Leather Studio Invoice")
    def generate_leather_studio_invoice(self, studio=None, class_booking=None, commission=None, material_order=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled invoice from classes, commissions, material orders and memberships.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``class_booking`` (default ``None``): Optional class booking value; the default or a generated value is used when omitted.
        - ``commission`` (default ``None``): Optional commission value; the default or a generated value is used when omitted.
        - ``material_order`` (default ``None``): Optional material order value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``studio_id``, ``studio_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``studio``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Leather Studio Invoice |
        """
        studio = studio or self.generate_leathercraft_studio()
        items = []
        if class_booking:
            items.append({"description": f"{class_booking.get('class_type', 'Leathercraft class')} - {class_booking.get('enrolled_count', 1)} seat(s)", "quantity": 1, "unit_price": float(class_booking.get("total_price", 0.0)) * max(1, int(class_booking.get("enrolled_count", 1)))})
        if commission:
            items.append({"description": f"Custom {commission.get('product_type', 'leather')} commission", "quantity": 1, "unit_price": float(commission.get("total_price", 0.0))})
        if material_order:
            items.append({"description": f"Leather material order {material_order.get('order_code', '')}", "quantity": 1, "unit_price": float(material_order.get("subtotal", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("total_fee", 0.0))})
        if not items:
            items.append({"description": "Leathercraft studio bench rental", "quantity": 1, "unit_price": float(studio.get("workshop_rental_hourly", 120.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"lci_{secrets.token_hex(4)}",
            "invoice_number": f"INV-LCS-{random.randint(100000, 999999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": studio.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "studio": studio,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes materials", "VAT 15%", "Member discount applied"]),
        }
        return self._merge_overrides(record, overrides)
