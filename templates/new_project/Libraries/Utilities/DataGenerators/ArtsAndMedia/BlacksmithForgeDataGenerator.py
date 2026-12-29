import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BlacksmithForgeDataGenerator:
    """
    Robot Framework library for blacksmith forge test data: forges, blacksmiths,
    metal stock, forged pieces, classes, tool rentals, commissions, material
    orders and invoices.

    Generators are dynamic, link related records through IDs and accept optional
    explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${forge}= | Generate Blacksmith Forge | city=Riyadh |
    | ${metal}= | Generate Forge Metal Stock | metal_type="Damascus Steel" |
    | ${piece}= | Generate Forged Piece | product_type=Knife |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PRODUCT_TYPES = ["Knife", "Sword", "Axe", "Door Handle", "Gate", "Chandelier", "Horseshoe", "Fire Poker", "Bottle Opener", "Jewelry", "Sculpture", "Tool Set", "Railing", "Bell"]
    TECHNIQUES = ["Forged", "Damascus", "Hammered", "Cast", "Welded", "Tempered", "Engraved", "Blackened", "Repoussé", "Pattern-welded"]
    METALS = ["Carbon Steel", "Stainless Steel", "Damascus Steel", "Iron", "Bronze", "Brass", "Copper", "Titanium", "Tool Steel"]
    TOOL_SETS = ["Basic Hammer Set", "Tongs Set", "Anvil Tools", "Chisel Set", "Forge Tuyere Kit", "Power Hammer Kit", "Finishing Set", "Full Forge Kit"]
    CLASS_TYPES = ["Intro to Blacksmithing", "Knife Making", "Damascus Basics", "Tool Making", "Decorative Ironwork", "Horseshoe Art", "Kids Forge", "Advanced Bladesmithing"]
    MEMBERSHIP_TIERS = {"Workshop": 349.0, "Smith": 699.0, "Master": 1299.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "AlUla", "Makkah", "Madinah", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    FORGE_NAMES = ["Iron Heart Forge", "Desert Anvil", "Steel & Flame", "The Hammer Works", "Crimson Forge", "Sultan Forge", "Old Town Smithy", "Spark Forge"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BlacksmithForgeDataGenerator.FIRST_NAMES)} {random.choice(BlacksmithForgeDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Forge Product Types")
    def get_forge_product_types(self):
        """Returns supported forged product types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Forge Product Types |
        """
        return list(self.PRODUCT_TYPES)

    @keyword("Get Forge Techniques")
    def get_forge_techniques(self):
        """Returns supported blacksmithing techniques.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Forge Techniques |
        """
        return list(self.TECHNIQUES)

    @keyword("Generate Blacksmith Forge")
    def generate_blacksmith_forge(self, name=None, city=None, status=None, overrides=None):
        """Generates a blacksmith forge with stations, hammers, fuel, classes and services.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``forge_id``, ``forge_code``, ``name``, ``owner_name``, ``master_smith``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``forge_stations``, ``anvils_count``, ``power_hammers``, ``gas_forges``, ``coal_forges``, ``max_students_per_class``, ``class_types``, ``techniques``, ``metals_stocked``, ``custom_commissions``, ``tool_sales``, ``metal_sales``, ``repair_service``, ``gallery_shop``, ``bench_rental_hourly``, ``monthly_membership``, ``intro_class_price``, ``safety_gear_provided``, ``ventilation_system``, ``classes_per_week``, ``staff_count``, ``opening_hours``, ``parking_spaces``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Blacksmith Forge |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.FORGE_NAMES)} {city}"
        stations = random.randint(2, 12)
        record = {
            "forge_id": f"bsf_{secrets.token_hex(4)}",
            "forge_code": f"BSF-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "master_smith": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"spark_{secrets.token_hex(3)}@forge.example.sa",
            "website": f"https://www.forge_{secrets.token_hex(2)}.example.sa",
            "forge_stations": stations,
            "anvils_count": random.randint(2, 16),
            "power_hammers": random.randint(0, 4),
            "gas_forges": stations,
            "coal_forges": random.randint(0, 4),
            "max_students_per_class": random.choice([4, 6, 8, 10]),
            "class_types": random.sample(self.CLASS_TYPES, k=random.randint(3, 7)),
            "techniques": random.sample(self.TECHNIQUES, k=random.randint(3, 7)),
            "metals_stocked": random.sample(self.METALS, k=random.randint(3, 7)),
            "custom_commissions": True,
            "tool_sales": random.choice([True, True, False]),
            "metal_sales": random.choice([True, True, False]),
            "repair_service": random.choice([True, True, False]),
            "gallery_shop": random.choice([True, True, False]),
            "bench_rental_hourly": round(random.uniform(80, 300), 2),
            "monthly_membership": self.MEMBERSHIP_TIERS["Smith"],
            "intro_class_price": round(random.uniform(250, 700), 2),
            "safety_gear_provided": True,
            "ventilation_system": True,
            "classes_per_week": random.randint(2, 16),
            "staff_count": random.randint(2, 20),
            "opening_hours": random.choice(["09:00-18:00", "10:00-20:00", "12:00-21:00", "09:00-17:00"]),
            "parking_spaces": random.randint(4, 35),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "reviews_count": random.randint(5, 1100),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Weekend knife classes", "Custom gates and railings", "Damascus steel workshops", "Tool rental available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Blacksmith")
    def generate_blacksmith(self, forge=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a blacksmith/artisan profile with specialty, certifications and experience.

        Arguments:
        - ``forge`` (default ``None``): Optional forge value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``blacksmith_id``, ``blacksmith_code``, ``forge_id``, ``forge_name``, ``name``, ``email``, ``phone``, ``specialty``, ``product_focus``, ``experience_years``, ``training_background``, ``certifications``, ``classes_taught``, ``pieces_created``, ``commissions_accepted``, ``forge_resident``, ``rating``, ``forge``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Blacksmith |
        """
        forge = forge or self.generate_blacksmith_forge()
        name = name or self._person()
        record = {
            "blacksmith_id": f"bsm_{secrets.token_hex(4)}",
            "blacksmith_code": f"SMITH-{random.randint(1000, 9999)}",
            "forge_id": forge.get("forge_id"),
            "forge_name": forge.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@blacksmith.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(self.TECHNIQUES),
            "product_focus": random.sample(self.PRODUCT_TYPES, k=random.randint(2, 5)),
            "experience_years": random.randint(1, 30),
            "training_background": random.choice(["Forge Apprenticeship", "Bladesmith School", "Family Blacksmith", "Industrial Welding", "Art School", "Self-taught"]),
            "certifications": random.sample(["Welding Certificate", "First Aid", "Fire Safety", "Bladesmith Guild", "Metalwork Instructor"], k=random.randint(1, 3)),
            "classes_taught": random.randint(0, 600),
            "pieces_created": random.randint(20, 5000),
            "commissions_accepted": random.choice([True, True, False]),
            "forge_resident": random.choice([True, True, False]),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "forge": forge,
            "status": status or random.choice(["active", "active", "active", "teaching", "on_leave", "inactive"]),
            "notes": random.choice(["", "Damascus specialist", "Teaches beginner classes", "Custom kitchen knives", "Architectural ironwork"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Forge Metal Stock")
    def generate_forge_metal_stock(self, forge=None, metal_type=None, weight_kg=None, status=None, overrides=None):
        """Generates a metal stock record with form, grade, dimensions, weight and cost.

        Arguments:
        - ``forge`` (default ``None``): Optional forge value; the default or a generated value is used when omitted.
        - ``metal_type`` (default ``None``): Optional metal type override; a realistic value is chosen when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``stock_id``, ``stock_code``, ``forge_id``, ``forge_name``, ``metal_type``, ``form``, ``grade``, ``dimensions_mm``, ``length_cm``, ``weight_kg``, ``quantity_pieces``, ``cost_per_kg``, ``total_cost``, ``supplier``, ``received_date``, ``storage_location``, ``condition``, ``carbide``, ``forge``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forge Metal Stock |
        """
        forge = forge or self.generate_blacksmith_forge()
        metal_type = metal_type or random.choice(self.METALS)
        weight = float(weight_kg) if weight_kg is not None else round(random.uniform(2, 80), 2)
        cost_per_kg = round(random.uniform(15, 180), 2)
        record = {
            "stock_id": f"bsk_{secrets.token_hex(4)}",
            "stock_code": f"STK-{random.randint(1000, 9999)}",
            "forge_id": forge.get("forge_id"),
            "forge_name": forge.get("name"),
            "metal_type": metal_type,
            "form": random.choice(["Bar", "Round bar", "Flat bar", "Square bar", "Sheet", "Plate", "Billet", "Billets", "Recycled scrap"]),
            "grade": random.choice(["1018", "1045", "1075", "1084", "1095", "4140", "5160", "O1", "W2", "A36"]),
            "dimensions_mm": f"{random.randint(10, 100)} x {random.randint(6, 100)} x {random.randint(300, 3000)}",
            "length_cm": random.randint(30, 300),
            "weight_kg": weight,
            "quantity_pieces": random.randint(1, 30),
            "cost_per_kg": cost_per_kg,
            "total_cost": round(weight * cost_per_kg, 2),
            "supplier": random.choice(["Gulf Steel", "Saudi Metal Co", "Industrial Supply", "Al Noor Metals", "Recycled Steel Hub"]),
            "received_date": self._date_from_days(-random.randint(1, 180)).isoformat(),
            "storage_location": random.choice(["Rack A", "Rack B", "Floor bay", "Outdoor rack", "Stock room"]),
            "condition": random.choice(["New", "New", "Good", "Rust surface", "Recycled"]),
            "carbide": random.choice([False, False, True]),
            "forge": forge,
            "currency": forge.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "reserved", "low_stock", "used", "damaged"]),
            "notes": random.choice(["", "Good for Damascus billets", "Clean steel", "Needs cleaning", "Limited stock"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Forged Piece")
    def generate_forged_piece(self, forge=None, blacksmith=None, product_type=None, technique=None, metal=None, status=None, overrides=None):
        """Generates a forged piece with dimensions, weight, labor, price and inventory.

        Arguments:
        - ``forge`` (default ``None``): Optional forge value; the default or a generated value is used when omitted.
        - ``blacksmith`` (default ``None``): Optional blacksmith value; the default or a generated value is used when omitted.
        - ``product_type`` (default ``None``): Optional product type override; a realistic value is chosen when omitted.
        - ``technique`` (default ``None``): Optional technique value; the default or a generated value is used when omitted.
        - ``metal`` (default ``None``): Optional metal value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``piece_id``, ``piece_code``, ``forge_id``, ``forge_name``, ``blacksmith_id``, ``blacksmith_name``, ``stock_id``, ``metal_type``, ``product_type``, ``technique``, ``blade_length_cm``, ``length_cm``, ``width_cm``, ``height_cm``, ``weight_grams``, ``hours_spent``, ``labor_cost``, ``material_cost``, ``price``, ``cost``, ``heat_treated``, ``handle_material``, ``finish``, ``signed``, ``stock_quantity``, ``created_at``, ``forge``, ``blacksmith``, ``metal``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forged Piece |
        """
        forge = forge or self.generate_blacksmith_forge()
        blacksmith = blacksmith or self.generate_blacksmith(forge=forge)
        metal = metal or self.generate_forge_metal_stock(forge=forge)
        product_type = product_type or random.choice(self.PRODUCT_TYPES)
        technique = technique or random.choice(self.TECHNIQUES)
        hours = round(random.uniform(1, 40), 1)
        material_cost = round(float(metal.get("cost_per_kg", 40.0)) * random.uniform(0.5, 4.0), 2)
        labor_rate = round(random.uniform(80, 300), 2)
        price = round((material_cost + hours * labor_rate) * random.uniform(1.7, 2.7), 2)
        record = {
            "piece_id": f"bsp_{secrets.token_hex(4)}",
            "piece_code": f"FP-{product_type[:3].upper()}-{random.randint(1000, 9999)}",
            "forge_id": forge.get("forge_id"),
            "forge_name": forge.get("name"),
            "blacksmith_id": blacksmith.get("blacksmith_id"),
            "blacksmith_name": blacksmith.get("name"),
            "stock_id": metal.get("stock_id"),
            "metal_type": metal.get("metal_type"),
            "product_type": product_type,
            "technique": technique,
            "blade_length_cm": round(random.uniform(8, 70), 1) if product_type in ("Knife", "Sword", "Axe") else None,
            "length_cm": round(random.uniform(5, 180), 1),
            "width_cm": round(random.uniform(3, 100), 1),
            "height_cm": round(random.uniform(1, 80), 1),
            "weight_grams": round(random.uniform(80, 12000), 1),
            "hours_spent": hours,
            "labor_cost": round(hours * labor_rate, 2),
            "material_cost": material_cost,
            "price": price,
            "cost": round(material_cost + hours * labor_rate, 2),
            "heat_treated": random.choice([True, True, False]),
            "handle_material": random.choice(["Wood", "Leather", "Micarta", "Bone", "Metal", "None"]) if product_type in ("Knife", "Sword", "Axe") else random.choice(["None", "Wood", "Metal"]),
            "finish": random.choice(["Polished", "Brushed", "Blackened", "Hammered", "Etched", "Raw"]),
            "signed": random.choice([True, True, False]),
            "stock_quantity": random.randint(0, 8),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 240))),
            "forge": forge,
            "blacksmith": blacksmith,
            "metal": metal,
            "currency": forge.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "for_sale", "sold", "commissioned", "on_display", "reserved"]),
            "notes": random.choice(["", "Hand forged", "Custom engraving", "Display piece", "Made to order"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Forge Class")
    def generate_forge_class(self, forge=None, instructor=None, class_type=None, capacity=None, start_date=None, hours=None, status=None, overrides=None):
        """Generates a forge class with schedule, capacity, fees, materials and safety rules.

        Arguments:
        - ``forge`` (default ``None``): Optional forge value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``class_type`` (default ``None``): Optional class type override; a realistic value is chosen when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``forge_id``, ``forge_name``, ``instructor_id``, ``instructor_name``, ``class_type``, ``technique``, ``project``, ``date``, ``start_time``, ``duration_hours``, ``capacity``, ``enrolled_count``, ``seats_available``, ``fee``, ``materials_fee``, ``total_price``, ``materials_included``, ``tools_included``, ``safety_gear_included``, ``age_min``, ``language``, ``forge``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forge Class |
        """
        forge = forge or self.generate_blacksmith_forge()
        instructor = instructor or self.generate_blacksmith(forge=forge)
        class_type = class_type or random.choice(self.CLASS_TYPES)
        cap = int(capacity) if capacity is not None else int(forge.get("max_students_per_class", 6) or 6)
        duration = float(hours) if hours is not None else random.choice([2, 3, 4, 6])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        fee = round(random.uniform(180, 900), 2)
        materials = round(random.uniform(40, 250), 2)
        total_fee = round(fee + materials, 2)
        enrolled = random.randint(0, cap)
        record = {
            "class_id": f"bsc_{secrets.token_hex(4)}",
            "class_code": f"CLS-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "forge_id": forge.get("forge_id"),
            "forge_name": forge.get("name"),
            "instructor_id": instructor.get("blacksmith_id"),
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
            "tools_included": True,
            "safety_gear_included": True,
            "age_min": random.choice([14, 16, 18]),
            "language": random.choice(["Arabic", "English", "Bilingual"]),
            "forge": forge,
            "instructor": instructor,
            "currency": forge.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Wear cotton clothing", "Closed-toe shoes required", "Take home a forged piece", "Safety briefing included"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Forge Tool Rental")
    def generate_forge_tool_rental(self, forge=None, blacksmith=None, tool_set=None, days=None, start_date=None, status=None, overrides=None):
        """Generates a tool rental with daily rate, deposit, duration, discount and total.

        Arguments:
        - ``forge`` (default ``None``): Optional forge value; the default or a generated value is used when omitted.
        - ``blacksmith`` (default ``None``): Optional blacksmith value; the default or a generated value is used when omitted.
        - ``tool_set`` (default ``None``): Optional tool set value; the default or a generated value is used when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``forge_id``, ``forge_name``, ``blacksmith_id``, ``blacksmith_name``, ``tool_set``, ``tool_count``, ``date``, ``days``, ``daily_rate``, ``subtotal``, ``deposit``, ``resident_discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``return_date``, ``condition_out``, ``returned``, ``late_fee``, ``forge``, ``blacksmith``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forge Tool Rental |
        """
        forge = forge or self.generate_blacksmith_forge()
        blacksmith = blacksmith or self.generate_blacksmith(forge=forge)
        tool_set = tool_set or random.choice(self.TOOL_SETS)
        duration = int(days) if days is not None else random.choice([1, 2, 3, 5, 7])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        daily = round(random.uniform(50, 200), 2)
        subtotal = round(daily * duration, 2)
        deposit = round(random.uniform(150, 700), 2)
        discount_pct = 15 if blacksmith.get("forge_resident") else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        record = {
            "rental_id": f"bsr_{secrets.token_hex(4)}",
            "rental_code": f"RENT-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "forge_id": forge.get("forge_id"),
            "forge_name": forge.get("name"),
            "blacksmith_id": blacksmith.get("blacksmith_id"),
            "blacksmith_name": blacksmith.get("name"),
            "tool_set": tool_set,
            "tool_count": random.randint(3, 18),
            "date": day.isoformat(),
            "days": duration,
            "daily_rate": daily,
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
            "forge": forge,
            "blacksmith": blacksmith,
            "currency": forge.get("currency", "SAR"),
            "status": status or random.choice(["requested", "confirmed", "confirmed", "picked_up", "returned", "late", "cancelled"]),
            "notes": random.choice(["", "ID held until return", "Tool count verified", "Deposit refundable"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Forge Commission")
    def generate_forge_commission(self, forge=None, blacksmith=None, customer_name=None, product_type=None, budget=None, status=None, overrides=None):
        """Generates a custom forge commission with budget, deposit, progress and due date.

        Arguments:
        - ``forge`` (default ``None``): Optional forge value; the default or a generated value is used when omitted.
        - ``blacksmith`` (default ``None``): Optional blacksmith value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``product_type`` (default ``None``): Optional product type override; a realistic value is chosen when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``commission_id``, ``commission_code``, ``forge_id``, ``forge_name``, ``blacksmith_id``, ``blacksmith_name``, ``customer_name``, ``customer_phone``, ``product_type``, ``technique``, ``metal_type``, ``dimensions``, ``monogram``, ``brief``, ``total_price``, ``deposit_percent``, ``deposit_amount``, ``balance_due``, ``start_date``, ``due_date``, ``progress_percent``, ``revisions_included``, ``delivery_method``, ``forge``, ``blacksmith``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forge Commission |
        """
        forge = forge or self.generate_blacksmith_forge()
        blacksmith = blacksmith or self.generate_blacksmith(forge=forge)
        product_type = product_type or random.choice(self.PRODUCT_TYPES)
        total = round(float(budget) if budget is not None else random.uniform(500, 15000), 2)
        deposit_pct = random.choice([30, 40, 50])
        deposit = round(total * deposit_pct / 100.0, 2)
        start = self._now().date()
        progress = random.choice([0, 10, 25, 40, 60, 80, 100])
        record = {
            "commission_id": f"bsx_{secrets.token_hex(4)}",
            "commission_code": f"COM-{random.randint(10000, 99999)}",
            "forge_id": forge.get("forge_id"),
            "forge_name": forge.get("name"),
            "blacksmith_id": blacksmith.get("blacksmith_id"),
            "blacksmith_name": blacksmith.get("name"),
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "product_type": product_type,
            "technique": random.choice(self.TECHNIQUES),
            "metal_type": random.choice(self.METALS),
            "dimensions": f"{random.randint(10, 180)} x {random.randint(5, 80)} x {random.randint(2, 40)} cm",
            "monogram": random.choice(["", "Arabic name", "English initials", "Date", "Family crest"]),
            "brief": random.choice(["Custom kitchen knife set", "Garden gate", "Stair railing", "Wedding gift", "Fireplace set", "Sculpture for lobby"]),
            "total_price": total,
            "deposit_percent": deposit_pct,
            "deposit_amount": deposit,
            "balance_due": round(total - deposit, 2),
            "start_date": start.isoformat(),
            "due_date": (start + timedelta(days=random.randint(10, 90))).isoformat(),
            "progress_percent": progress,
            "revisions_included": random.choice([1, 2, 3]),
            "delivery_method": random.choice(["Forge pickup", "Courier", "Installation"]),
            "forge": forge,
            "blacksmith": blacksmith,
            "currency": forge.get("currency", "SAR"),
            "status": status or random.choice(["inquiry", "quoted", "deposit_paid", "in_progress", "ready", "delivered", "cancelled"]),
            "notes": random.choice(["", "Customer approved sketch", "Rush order", "Delivery scheduled", "Final payment due on delivery"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Forge Material Order")
    def generate_forge_material_order(self, forge=None, supplier_name=None, metal_type=None, weight_kg=None, days_from_now=None, status=None, overrides=None):
        """Generates a metal material order with weight, cost, shipping, VAT and delivery.

        Arguments:
        - ``forge`` (default ``None``): Optional forge value; the default or a generated value is used when omitted.
        - ``supplier_name`` (default ``None``): Optional supplier name override; a realistic value is chosen when omitted.
        - ``metal_type`` (default ``None``): Optional metal type override; a realistic value is chosen when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``material_order_id``, ``order_code``, ``forge_id``, ``forge_name``, ``supplier_name``, ``order_date``, ``expected_delivery_date``, ``metal_type``, ``form``, ``grade``, ``weight_kg``, ``price_per_kg``, ``subtotal``, ``shipping_cost``, ``vat_amount``, ``total``, ``payment_method``, ``forge``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forge Material Order |
        """
        forge = forge or self.generate_blacksmith_forge()
        supplier = supplier_name or random.choice(["Gulf Steel", "Saudi Metal Co", "Industrial Supply", "Al Noor Metals", "Recycled Steel Hub"])
        metal_type = metal_type or random.choice(self.METALS)
        weight = float(weight_kg) if weight_kg is not None else round(random.uniform(10, 300), 2)
        day = self._date_from_days(days_from_now)
        cost_per_kg = round(random.uniform(15, 170), 2)
        subtotal = round(weight * cost_per_kg, 2)
        shipping = round(random.uniform(50, 500), 2)
        vat = round((subtotal + shipping) * 0.15, 2)
        record = {
            "material_order_id": f"bso_{secrets.token_hex(4)}",
            "order_code": f"PO-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "forge_id": forge.get("forge_id"),
            "forge_name": forge.get("name"),
            "supplier_name": supplier,
            "order_date": self._now().date().isoformat(),
            "expected_delivery_date": day.isoformat(),
            "metal_type": metal_type,
            "form": random.choice(["Bar", "Round bar", "Flat bar", "Sheet", "Plate", "Billet"]),
            "grade": random.choice(["1018", "1045", "1075", "1084", "1095", "4140", "5160"]),
            "weight_kg": weight,
            "price_per_kg": cost_per_kg,
            "subtotal": subtotal,
            "shipping_cost": shipping,
            "vat_amount": vat,
            "total": round(subtotal + shipping + vat, 2),
            "payment_method": random.choice(["Bank Transfer", "Card", "Cash on Delivery", "Credit Terms"]),
            "forge": forge,
            "currency": forge.get("currency", "SAR"),
            "status": status or random.choice(["requested", "confirmed", "in_transit", "received", "received", "partial", "delayed", "cancelled"]),
            "notes": random.choice(["", "Forklift offloading required", "Inspect for rust", "Rush order", "Cut to length required"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Forge Membership")
    def generate_forge_membership(self, forge=None, blacksmith=None, tier=None, months=None, status=None, overrides=None):
        """Generates a forge membership with tier, fees, benefits and validity dates.

        Arguments:
        - ``forge`` (default ``None``): Optional forge value; the default or a generated value is used when omitted.
        - ``blacksmith`` (default ``None``): Optional blacksmith value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``forge_id``, ``forge_name``, ``blacksmith_id``, ``blacksmith_name``, ``tier``, ``months``, ``monthly_fee``, ``total_fee``, ``discount_percent``, ``included_station_hours``, ``metal_discount_percent``, ``storage_locker``, ``start_date``, ``end_date``, ``auto_renew``, ``forge``, ``blacksmith``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forge Membership |
        """
        forge = forge or self.generate_blacksmith_forge()
        blacksmith = blacksmith or self.generate_blacksmith(forge=forge)
        tier = tier if tier in self.MEMBERSHIP_TIERS else random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([1, 3, 6, 12])
        monthly = self.MEMBERSHIP_TIERS[tier]
        total = round(monthly * duration, 2)
        start = self._now().date()
        record = {
            "membership_id": f"bsmem_{secrets.token_hex(4)}",
            "membership_number": f"BSM-{random.randint(100000, 999999)}",
            "forge_id": forge.get("forge_id"),
            "forge_name": forge.get("name"),
            "blacksmith_id": blacksmith.get("blacksmith_id"),
            "blacksmith_name": blacksmith.get("name"),
            "tier": tier,
            "months": duration,
            "monthly_fee": monthly,
            "total_fee": total,
            "discount_percent": {"Workshop": 10, "Smith": 15, "Master": 25}.get(tier, 10),
            "included_station_hours": {"Workshop": 8, "Smith": 20, "Master": 50}.get(tier, 8),
            "metal_discount_percent": {"Workshop": 5, "Smith": 10, "Master": 15}.get(tier, 5),
            "storage_locker": tier != "Workshop",
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration * 30)).isoformat(),
            "auto_renew": random.choice([True, True, False]),
            "forge": forge,
            "blacksmith": blacksmith,
            "currency": forge.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Tool library access", "Priority class booking", "Metal stock discount"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Forge Invoice")
    def generate_forge_invoice(self, forge=None, class_booking=None, commission=None, material_order=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled forge invoice from classes, commissions, orders and memberships.

        Arguments:
        - ``forge`` (default ``None``): Optional forge value; the default or a generated value is used when omitted.
        - ``class_booking`` (default ``None``): Optional class booking value; the default or a generated value is used when omitted.
        - ``commission`` (default ``None``): Optional commission value; the default or a generated value is used when omitted.
        - ``material_order`` (default ``None``): Optional material order value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``forge_id``, ``forge_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``forge``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forge Invoice |
        """
        forge = forge or self.generate_blacksmith_forge()
        items = []
        if class_booking:
            items.append({"description": f"{class_booking.get('class_type', 'Forge class')} - {class_booking.get('enrolled_count', 1)} seat(s)", "quantity": 1, "unit_price": float(class_booking.get("total_price", 0.0)) * max(1, int(class_booking.get("enrolled_count", 1)))})
        if commission:
            items.append({"description": f"Custom {commission.get('product_type', 'forged')} commission", "quantity": 1, "unit_price": float(commission.get("total_price", 0.0))})
        if material_order:
            items.append({"description": f"Metal order {material_order.get('order_code', '')}", "quantity": 1, "unit_price": float(material_order.get("subtotal", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("total_fee", 0.0))})
        if not items:
            items.append({"description": "Forge bench rental", "quantity": 1, "unit_price": float(forge.get("bench_rental_hourly", 120.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"bsi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-BSF-{random.randint(100000, 999999)}",
            "forge_id": forge.get("forge_id"),
            "forge_name": forge.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": forge.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "forge": forge,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes materials", "VAT 15%", "Member discount applied"]),
        }
        return self._merge_overrides(record, overrides)
