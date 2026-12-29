import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CeramicsDataGenerator:
    """
    Robot Framework library for ceramics/pottery studio test data: clay batches,
    pottery pieces, kiln firings, glaze recipes, classes, studio inventory and
    ceramic sale orders.

    Examples:
    | ${piece}= | Generate Pottery Piece | form="Vase" |
    | ${firing}= | Generate Kiln Firing | pieces=[${piece}] |
    | ${order}= | Generate Ceramic Sale Order | pieces=[${piece}] |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CLAY_TYPES = ["Stoneware", "Porcelain", "Earthenware", "Terracotta", "Raku", "Paper Clay", "Grogged Stoneware", "Ball Clay"]
    GLAZE_TYPES = ["Celadon", "Tenmoku", "Shino", "Ash", "Crystalline", "Raku", "Matte", "Gloss", "Crawl", "Slipware"]
    GLAZE_COLORS = ["White", "Celadon Green", "Tenmoku Brown", "Cobalt Blue", "Turquoise", "Cream", "Black", "Amber", "Rose", "Sage"]
    KILN_TYPES = ["Electric", "Gas Reduction", "Wood Firing", "Raku", "Salt", "Soda", "Test Kiln"]
    FORMS = ["Mug", "Bowl", "Plate", "Vase", "Teapot", "Jug", "Jar", "Planter", "Cup", "Saucer", "Sculpture", "Tile", "Lamp Base"]
    METHODS = ["Wheel Throwing", "Hand Building", "Slip Casting", "Coil Building", "Slab Building", "Press Molding", "Extrusion"]
    STAGES = ["greenware", "leather_hard", "bone_dry", "bisque", "glazed", "glaze_fired", "finished", "rejected"]
    CONE_TEMPS = {"06": 999, "04": 1060, "02": 1100, "4": 1180, "5": 1220, "6": 1240, "10": 1300}
    LEVELS = ["Beginner", "Beginner", "Intermediate", "Advanced", "Kids", "Family", "Masterclass"]
    INVENTORY_CATEGORIES = ["Clay", "Glaze", "Oxides", "Tools", "Kiln Furniture", "Packaging", "Safety Gear", "Wheel Parts"]
    INVENTORY_ITEMS = [
        ("Stoneware Clay 25kg", "Clay", "bag"), ("Porcelain Clay 12.5kg", "Clay", "bag"),
        ("Cobalt Oxide", "Oxides", "kg"), ("Copper Carbonate", "Oxides", "kg"),
        ("Mason Stains", "Glaze", "kg"), ("Glaze Base Clear", "Glaze", "kg"),
        ("Rolling Pin", "Tools", "piece"), ("Rib Set", "Tools", "set"),
        ("Kiln Shelf", "Kiln Furniture", "piece"), ("Kiln Posts", "Kiln Furniture", "set"),
        ("Bubble Wrap", "Packaging", "roll"), ("Glove Set", "Safety Gear", "pair"),
    ]
    STATUSES = ["planned", "in_progress", "completed", "completed", "failed", "cancelled"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    INSTRUCTORS = ["Ahmed Al-Harbi", "Sara Al-Qahtani", "Khalid Al-Otaibi", "Noura Al-Ghamdi", "Omar Al-Zahrani"]
    STUDIOS = ["Studio 1", "Studio 2", "Wheel Room", "Hand Building Room", "Kids Studio", "Glaze Lab"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Clay Types")
    def get_clay_types(self):
        """Returns supported clay types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Clay Types |
        """
        return list(self.CLAY_TYPES)

    @keyword("Get Glaze Types")
    def get_glaze_types(self):
        """Returns supported glaze types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Glaze Types |
        """
        return list(self.GLAZE_TYPES)

    @keyword("Get Kiln Types")
    def get_kiln_types(self):
        """Returns supported kiln types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Kiln Types |
        """
        return list(self.KILN_TYPES)

    @keyword("Generate Clay Batch")
    def generate_clay_batch(self, clay_type=None, weight_kg=None, supplier=None, status=None):
        """Generates a clay batch with moisture, shrinkage, weight and cost.

        Arguments:
        - ``clay_type`` (default ``None``): Optional clay type override; a realistic value is chosen when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``supplier`` (default ``None``): Optional supplier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_number``, ``clay_type``, ``weight_kg``, ``remaining_kg``, ``moisture_percent``, ``shrinkage_percent``, ``plasticity``, ``grog_percent``, ``supplier``, ``cost_per_kg``, ``total_cost``, ``currency``, ``mixed_date``, ``age_days``, ``wedged``, ``recycled``, ``location``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Clay Batch |
        """
        clay_type = clay_type or random.choice(self.CLAY_TYPES)
        if clay_type not in self.CLAY_TYPES:
            raise ValueError(f"Unsupported clay_type '{clay_type}'")
        weight = round(float(weight_kg), 2) if weight_kg is not None else random.choice([10, 25, 50, 100, 250, 500])
        cost_per_kg = round(random.uniform(4, 28), 2)
        mixed = date.today() - timedelta(days=random.randint(0, 60))
        return {
            "batch_id": f"clb_{secrets.token_hex(4)}",
            "batch_number": f"CB-{random.randint(100000, 999999)}",
            "clay_type": clay_type,
            "weight_kg": weight,
            "remaining_kg": round(weight * random.uniform(0.0, 1.0), 2),
            "moisture_percent": round(random.uniform(14.0, 24.0), 1),
            "shrinkage_percent": round(random.uniform(8.0, 16.0), 1),
            "plasticity": random.choice(["high", "medium", "low", "excellent"]),
            "grog_percent": random.choice([0, 0, 5, 10, 15, 20]),
            "supplier": supplier or random.choice(["Saudi Clay Co.", "Riyadh Ceramic Supplies", "Desert Kiln", "Imported - UK", "Local Potters Guild"]),
            "cost_per_kg": cost_per_kg,
            "total_cost": round(weight * cost_per_kg, 2),
            "currency": "SAR",
            "mixed_date": mixed.isoformat(),
            "age_days": (date.today() - mixed).days,
            "wedged": random.choice([True, True, False]),
            "recycled": random.choice([True, False]),
            "location": random.choice(["Clay Room Shelf 1", "Clay Room Shelf 2", "Studio 1 Bin", "Storage Room"]),
            "status": status or random.choice(["available", "available", "available", "in_use", "dry", "contaminated"]),
            "notes": random.choice(["", "Good workability", "Needs more wedging", "Slightly dry - add water", "Local clay blend"]),
        }

    @keyword("Generate Pottery Piece")
    def generate_pottery_piece(self, name=None, form=None, clay_type=None, glaze=None, method=None, stage=None, status=None):
        """Generates a pottery piece with clay, glaze, dimensions, stage and price.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``form`` (default ``None``): Optional form value; the default or a generated value is used when omitted.
        - ``clay_type`` (default ``None``): Optional clay type override; a realistic value is chosen when omitted.
        - ``glaze`` (default ``None``): Optional glaze value; the default or a generated value is used when omitted.
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.
        - ``stage`` (default ``None``): Optional pottery stage override; a realistic stage is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``piece_id``, ``piece_code``, ``name``, ``form``, ``method``, ``clay_type``, ``glaze_type``, ``glaze_color``, ``dimensions_cm``, ``weight_g``, ``wall_thickness_mm``, ``stage``, ``firing_cone``, ``food_safe``, ``dishwasher_safe``, ``microwave_safe``, ``artist``, ``studio``, ``created_date``, ``price``, ``cost``, ``currency``, ``edition_number``, ``unique_piece``, ``for_sale``, ``status``, ``notes``, ``height``, ``diameter``, ``width``.

        Example:
        | ${result}= | Generate Pottery Piece |
        """
        form = form or random.choice(self.FORMS)
        if form not in self.FORMS:
            raise ValueError(f"Unsupported form '{form}'")
        clay_type = clay_type or random.choice(self.CLAY_TYPES)
        glaze = glaze or random.choice(self.GLAZE_TYPES)
        if glaze not in self.GLAZE_TYPES:
            glaze = random.choice(self.GLAZE_TYPES)
        method = method or random.choice(self.METHODS)
        now = self._now()
        price = round(random.uniform(25, 1800), 2)
        return {
            "piece_id": f"pce_{secrets.token_hex(4)}",
            "piece_code": f"PC-{now.year}-{random.randint(10000, 99999)}",
            "name": name or f"{random.choice(['Handmade', 'Rustic', 'Modern', 'Traditional', 'Speckled', 'Minimal'])} {glaze} {form}",
            "form": form,
            "method": method,
            "clay_type": clay_type,
            "glaze_type": glaze,
            "glaze_color": random.choice(self.GLAZE_COLORS),
            "dimensions_cm": {
                "height": round(random.uniform(3, 55), 1),
                "diameter": round(random.uniform(4, 40), 1),
                "width": round(random.uniform(4, 45), 1),
            },
            "weight_g": random.randint(80, 6500),
            "wall_thickness_mm": round(random.uniform(2.0, 12.0), 1),
            "stage": stage or random.choice(self.STAGES),
            "firing_cone": random.choice(list(self.CONE_TEMPS.keys())),
            "food_safe": random.choice([True, True, False]),
            "dishwasher_safe": random.choice([True, False]),
            "microwave_safe": random.choice([True, False]),
            "artist": random.choice(self.INSTRUCTORS),
            "studio": random.choice(self.STUDIOS),
            "created_date": (date.today() - timedelta(days=random.randint(0, 120))).isoformat(),
            "price": price,
            "cost": round(price * random.uniform(0.25, 0.55), 2),
            "currency": "SAR",
            "edition_number": f"{random.randint(1, 20)}/{random.choice([1, 5, 10, 20, 50])}",
            "unique_piece": random.choice([True, True, False]),
            "for_sale": random.choice([True, True, False]),
            "status": status or random.choice(["in_progress", "in_progress", "ready", "ready", "sold", "exhibited", "rejected", "gifted"]),
            "notes": random.choice(["", "Subtle glaze pooling", "Small crack on base", "Award-winning design", "Custom order for client"]),
        }

    @keyword("Generate Kiln Firing")
    def generate_kiln_firing(self, kiln_type=None, pieces=None, cone=None, status=None):
        """Generates a kiln firing with schedule, temperatures, pieces and result.

        Arguments:
        - ``kiln_type`` (default ``None``): Optional kiln type override; a realistic value is chosen when omitted.
        - ``pieces`` (default ``None``): Optional pieces value; the default or a generated value is used when omitted.
        - ``cone`` (default ``None``): Optional cone value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``firing_id``, ``firing_number``, ``kiln_name``, ``kiln_type``, ``firing_type``, ``cone``, ``target_temperature_c``, ``peak_temperature_c``, ``ramp_schedule``, ``hold_minutes``, ``started_at``, ``ended_at``, ``firing_hours``, ``cooling_hours``, ``pieces``, ``pieces_count``, ``successful_pieces``, ``defects``, ``result``, ``energy_kwh``, ``operator``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Kiln Firing |
        """
        kiln_type = kiln_type or random.choice(self.KILN_TYPES)
        if kiln_type not in self.KILN_TYPES:
            raise ValueError(f"Unsupported kiln_type '{kiln_type}'")
        if pieces:
            piece_list = list(pieces)
        else:
            piece_list = [self.generate_pottery_piece(stage="greenware") for _ in range(random.randint(1, 6))]
        cone = str(cone) if cone is not None else random.choice(["04", "5", "6", "10"])
        max_temp = self.CONE_TEMPS.get(cone, 1220)
        duration = random.randint(6, 36)
        cooling = random.randint(8, 24)
        start = self._now() - timedelta(days=random.randint(0, 15), hours=random.randint(1, 8))
        defects = random.sample(["Warping", "Crazing", "Bloating", "Dunting", "Pinholing", "Glaze crawl", "Overfired", "Underfired", "None"], k=1)
        return {
            "firing_id": f"klf_{secrets.token_hex(4)}",
            "firing_number": f"KF-{date.today().year}-{random.randint(100, 999)}",
            "kiln_name": f"{random.choice(['Kiln A', 'Kiln B', 'Kiln C', 'Test Kiln', 'Raku Kiln'])} ({kiln_type})",
            "kiln_type": kiln_type,
            "firing_type": random.choice(["Bisque", "Glaze", "Raku", "Crystalline", "Test", "Decal"]),
            "cone": cone,
            "target_temperature_c": max_temp,
            "peak_temperature_c": max_temp + random.randint(-10, 15),
            "ramp_schedule": random.choice(["Slow", "Medium", "Fast", "Custom Hold"]),
            "hold_minutes": random.choice([0, 10, 15, 20, 30, 60]),
            "started_at": self._iso(start),
            "ended_at": self._iso(start + timedelta(hours=duration, minutes=cooling * 60)),
            "firing_hours": duration,
            "cooling_hours": cooling,
            "pieces": piece_list,
            "pieces_count": len(piece_list),
            "successful_pieces": max(0, len(piece_list) - random.randint(0, max(1, len(piece_list) // 3))),
            "defects": defects,
            "result": "success" if defects == ["None"] else random.choice(["partial", "success", "failed"]),
            "energy_kwh": round(duration * random.uniform(2.5, 12.0), 1),
            "operator": random.choice(self.INSTRUCTORS),
            "status": status or random.choice(["planned", "loading", "firing", "cooling", "completed", "completed", "failed"]),
            "notes": random.choice(["", "Hold at peak 20 min", "Slow cool to avoid dunting", "Check witness cones", "Kiln shelves cleaned"]),
        }

    @keyword("Generate Glaze Recipe")
    def generate_glaze_recipe(self, name=None, glaze_type=None, base_glaze=None, firing_cone=None, status=None):
        """Generates a glaze recipe with materials, colorants, firing cone and test result.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``glaze_type`` (default ``None``): Optional glaze type override; a realistic value is chosen when omitted.
        - ``base_glaze`` (default ``None``): Optional base glaze value; the default or a generated value is used when omitted.
        - ``firing_cone`` (default ``None``): Optional firing cone value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``recipe_id``, ``recipe_code``, ``name``, ``glaze_type``, ``surface``, ``color``, ``base_glaze``, ``materials``, ``colorants``, ``firing_cone``, ``firing_temperature_c``, ``atmosphere``, ``food_safe``, ``lead_free``, ``test_tile_result``, ``layer_thickness``, ``application``, ``status``, ``created_by``, ``created_at``, ``notes``.

        Example:
        | ${result}= | Generate Glaze Recipe |
        """
        glaze_type = glaze_type or random.choice(self.GLAZE_TYPES)
        if glaze_type not in self.GLAZE_TYPES:
            raise ValueError(f"Unsupported glaze_type '{glaze_type}'")
        base = base_glaze or random.choice(["Feldspar Base", "Nepheline Syenite Base", "Boro Glaze Base", "Ash Base", "Clear Base", "Matte Base"])
        cone = str(firing_cone) if firing_cone is not None else random.choice(["04", "5", "6", "10"])
        materials = [
            {"material": base, "percent": random.choice([40, 45, 50, 55, 60])},
            {"material": random.choice(["Silica", "Flint", "Quartz"]), "percent": random.choice([15, 20, 25, 30])},
            {"material": random.choice(["Whiting", "Dolomite", "Barium Carbonate"]), "percent": random.choice([10, 15, 20])},
            {"material": random.choice(["Kaolin", "Ball Clay", "Bentonite"]), "percent": random.choice([5, 8, 10, 12])},
        ]
        used = sum(item["percent"] for item in materials)
        if used < 100:
            materials.append({"material": random.choice(["Frit 3134", "Potash Feldspar", "Talc"]), "percent": 100 - used})
        colorants = []
        if random.random() < 0.75:
            colorants.append({"material": random.choice(["Cobalt Oxide", "Copper Carbonate", "Iron Oxide", "Manganese Dioxide", "Rutile", "Chrome Oxide"]), "percent": round(random.uniform(0.5, 6.0), 2)})
        return {
            "recipe_id": f"glz_{secrets.token_hex(4)}",
            "recipe_code": f"GR-{random.randint(1000, 9999)}",
            "name": name or f"{glaze_type} {random.choice(self.GLAZE_COLORS)} Glaze",
            "glaze_type": glaze_type,
            "surface": random.choice(["glossy", "semi-matte", "matte", "satin", "crawling", "crystal"]),
            "color": random.choice(self.GLAZE_COLORS),
            "base_glaze": base,
            "materials": materials,
            "colorants": colorants,
            "firing_cone": cone,
            "firing_temperature_c": self.CONE_TEMPS.get(cone, 1220),
            "atmosphere": random.choice(["Oxidation", "Reduction", "Neutral", "Wood Ash"]),
            "food_safe": random.choice([True, True, False]),
            "lead_free": random.choice([True, True, True, False]),
            "test_tile_result": random.choice(["good", "good", "good", "too_runny", "too_dry", "crawling", "color_off", "crazing"]),
            "layer_thickness": random.choice(["thin", "medium", "thick"]),
            "application": random.choice(["Dip", "Pour", "Spray", "Brush", "Layering"]),
            "status": status or random.choice(["testing", "approved", "approved", "rejected", "archived"]),
            "created_by": random.choice(self.INSTRUCTORS),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 300))),
            "notes": random.choice(["", "Great breaking on edges", "Needs 2% less colorant", "Works well over dark clay", "Test again at cone 6"]),
        }

    @keyword("Generate Pottery Class")
    def generate_pottery_class(self, title=None, instructor_name=None, level=None, capacity=None, fee=None, status=None):
        """Generates a pottery class with schedule, enrollment, fee and studio details.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``instructor_name`` (default ``None``): Optional instructor name override; a realistic value is chosen when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``fee`` (default ``None``): Optional fee value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``title``, ``level``, ``instructor_name``, ``studio``, ``city``, ``start_date``, ``end_date``, ``sessions``, ``session_duration_minutes``, ``day_of_week``, ``time_slot``, ``capacity``, ``enrolled``, ``spots_available``, ``waitlist_count``, ``fee``, ``currency``, ``materials_included``, ``firing_included``, ``age_group``, ``language``, ``description``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Pottery Class |
        """
        level = level or random.choice(self.LEVELS)
        if level not in self.LEVELS:
            level = "Beginner"
        course = title or f"{level} {random.choice(['Wheel Throwing', 'Hand Building', 'Glazing & Firing', 'Ceramic Sculpture', 'Kids Pottery', 'Raku Workshop', 'Surface Decoration'])}"
        cap = int(capacity) if capacity is not None else random.choice([6, 8, 10, 12, 15, 20])
        enrolled = random.randint(0, cap)
        sessions = random.choice([1, 3, 4, 6, 8])
        start = date.today() + timedelta(days=random.choice([3, 7, 14, 21, 30]))
        class_fee = round(float(fee), 2) if fee is not None else round(random.uniform(120, 1200), 2)
        return {
            "class_id": f"cls_{secrets.token_hex(4)}",
            "class_code": f"POT-{start.year}-{random.randint(100, 999)}",
            "title": course,
            "level": level,
            "instructor_name": instructor_name or random.choice(self.INSTRUCTORS),
            "studio": random.choice(self.STUDIOS),
            "city": random.choice(self.CITIES),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=(sessions - 1) * 7)).isoformat(),
            "sessions": sessions,
            "session_duration_minutes": random.choice([90, 120, 150, 180]),
            "day_of_week": random.choice(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Saturday"]),
            "time_slot": random.choice(["10:00-12:00", "16:00-18:00", "18:00-20:00", "19:30-21:30"]),
            "capacity": cap,
            "enrolled": enrolled,
            "spots_available": cap - enrolled,
            "waitlist_count": random.randint(0, 10),
            "fee": class_fee,
            "currency": "SAR",
            "materials_included": random.choice([True, True, False]),
            "firing_included": random.choice([True, False]),
            "age_group": random.choice(["Adults", "Teens", "Kids 6-10", "Family", "All Ages"]),
            "language": random.choice(["Arabic", "English", "Arabic & English"]),
            "description": f"{sessions}-session {course.lower()} course covering clay preparation, forming, finishing and glazing.",
            "status": status or random.choice(["open", "open", "open", "full", "in_progress", "completed", "cancelled"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 90))),
        }

    @keyword("Generate Studio Inventory Item")
    def generate_studio_inventory_item(self, item_name=None, category=None, quantity=None):
        """Generates a pottery studio inventory record with stock, reorder level and supplier.

        Arguments:
        - ``item_name`` (default ``None``): Optional item name override; a realistic value is chosen when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.

        Returns:
        Dictionary with keys: ``inventory_id``, ``item_code``, ``item_name``, ``category``, ``unit``, ``quantity_on_hand``, ``quantity_reserved``, ``quantity_available``, ``reorder_level``, ``reorder_needed``, ``unit_cost``, ``total_value``, ``currency``, ``supplier``, ``location``, ``last_restock_date``, ``expiry_date``, ``status``, ``updated_at``.

        Example:
        | ${result}= | Generate Studio Inventory Item |
        """
        if item_name:
            entry = next((item for item in self.INVENTORY_ITEMS if item_name.lower() in item[0].lower()), None)
            item = entry or (item_name, category or "Tools", "piece")
        elif category:
            pool = [entry for entry in self.INVENTORY_ITEMS if entry[1].lower() == str(category).lower()] or self.INVENTORY_ITEMS
            item = random.choice(pool)
        else:
            item = random.choice(self.INVENTORY_ITEMS)
        qty = int(quantity) if quantity is not None else random.randint(0, 120)
        reorder = random.choice([3, 5, 10, 15, 20])
        unit_cost = round(random.uniform(3, 180), 2)
        return {
            "inventory_id": f"inv_{secrets.token_hex(4)}",
            "item_code": f"ST-{random.randint(10000, 99999)}",
            "item_name": item[0],
            "category": item[1],
            "unit": item[2],
            "quantity_on_hand": qty,
            "quantity_reserved": min(qty, random.randint(0, max(1, qty // 5))) if qty else 0,
            "quantity_available": qty - (min(qty, random.randint(0, max(1, qty // 5))) if qty else 0),
            "reorder_level": reorder,
            "reorder_needed": qty <= reorder,
            "unit_cost": unit_cost,
            "total_value": round(qty * unit_cost, 2),
            "currency": "SAR",
            "supplier": random.choice(["Saudi Clay Co.", "Riyadh Ceramic Supplies", "Desert Kiln", "Glaze Masters", "Local Hardware"]),
            "location": random.choice(["Storage Room A", "Storage Room B", "Glaze Lab Cupboard", "Studio 1 Shelf", "Kiln Room"]),
            "last_restock_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "expiry_date": (date.today() + timedelta(days=random.randint(30, 900))).isoformat() if item[1] in ("Glaze", "Oxides") else None,
            "status": "out_of_stock" if qty == 0 else ("low_stock" if qty <= reorder else random.choice(["in_stock", "in_stock", "in_stock", "damaged"])),
            "updated_at": self._iso(self._now()),
        }

    @keyword("Generate Ceramic Sale Order")
    def generate_ceramic_sale_order(self, customer_name=None, pieces=None, city=None, status=None):
        """Generates a ceramic sale order with piece lines, shipping, VAT and total.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``pieces`` (default ``None``): Optional pieces value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``city``, ``delivery_address``, ``items``, ``items_count``, ``total_quantity``, ``subtotal``, ``shipping_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``gift_wrap``, ``packaging``, ``delivery_date``, ``status``, ``created_at``, ``notes``.

        Example:
        | ${result}= | Generate Ceramic Sale Order |
        """
        if pieces:
            piece_list = list(pieces)
        else:
            piece_list = [self.generate_pottery_piece() for _ in range(random.randint(1, 4))]
        items = []
        subtotal = 0.0
        for piece in piece_list:
            qty = random.randint(1, 2)
            line = round(float(piece.get("price", 200)) * qty, 2)
            subtotal += line
            items.append({
                "piece_id": piece.get("piece_id"),
                "name": piece.get("name"),
                "quantity": qty,
                "unit_price": float(piece.get("price", 200)),
                "line_total": line,
            })
        subtotal = round(subtotal, 2)
        city = city or random.choice(self.CITIES)
        shipping = random.choice([0.0, 0.0, 25.0, 45.0, 80.0])
        vat = round((subtotal + shipping) * 0.15, 2)
        now = self._now()
        return {
            "order_id": f"cso_{secrets.token_hex(5)}",
            "order_number": f"CO-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "delivery_address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {city}",
            "items": items,
            "items_count": len(items),
            "total_quantity": sum(item["quantity"] for item in items),
            "subtotal": subtotal,
            "shipping_fee": shipping,
            "vat": vat,
            "total": round(subtotal + shipping + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Bank Transfer", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "pending", "partial"]),
            "gift_wrap": random.choice([True, False]),
            "packaging": random.choice(["Double boxed", "Bubble wrap + box", "Gift box", "In-store pickup"]),
            "delivery_date": (now.date() + timedelta(days=random.choice([2, 3, 5, 7, 10]))).isoformat(),
            "status": status or random.choice(["new", "confirmed", "packed", "shipped", "delivered", "delivered", "cancelled", "returned"]),
            "created_at": self._iso(now),
            "notes": random.choice(["", "Fragile - handle with care", "Include artist card", "Customer will pick up", "Custom gift message"]),
        }
