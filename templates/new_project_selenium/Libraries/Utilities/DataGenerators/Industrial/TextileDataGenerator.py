import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TextileDataGenerator:
    """
    Robot Framework library for textile/apparel-manufacturing test data: fabric
    rolls, yarn lots, production orders, dye batches, weaving machines, quality
    inspections and garment samples.

    Examples:
    | ${roll}= | Generate Fabric Roll | fabric_type="Cotton" |
    | ${order}= | Generate Textile Production Order | quantity_m=5000 |
    | ${inspection}= | Generate Textile Quality Inspection | roll=${roll} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FABRIC_TYPES = ["Cotton", "Linen", "Polyester", "Viscose", "Wool", "Silk", "Denim", "Jersey", "Twill", "Poplin", "Chiffon", "Velvet", "Satin"]
    YARN_TYPES = ["Combed Cotton", "Carded Cotton", "Polyester Filament", "Spun Polyester", "Linen Flax", "Wool Worsted", "Viscose Rayon", "Blended PC", "Chenille", "Lycra"]
    WEAVE_TYPES = ["Plain", "Twill", "Satin", "Jacquard", "Rib", "Interlock", "Pique", "Herringbone", "Dobby"]
    DYE_TYPES = ["Reactive", "Disperse", "Vat", "Acid", "Pigment", "Direct", "Natural"]
    COLORS = ["White", "Black", "Navy", "Beige", "Olive", "Burgundy", "Grey", "Sky Blue", "Dusty Rose", "Emerald", "Cream", "Charcoal"]
    MACHINE_TYPES = ["Air Jet Loom", "Rapier Loom", "Water Jet Loom", "Circular Knitting", "Warp Knitting", "Dyeing Machine", "Stenter", "Printing Machine"]
    MACHINE_STATUSES = ["running", "running", "running", "idle", "maintenance", "fault", "stopped"]
    ORDER_STAGES = ["planning", "yarn_preparation", "weaving", "dyeing", "finishing", "inspection", "packing", "shipped", "cancelled"]
    DEFECTS = ["Broken end", "Weft float", "Stain", "Hole", "Color streak", "Slub", "Oil spot", "Loose tension", "Shade variation", "Crease mark", "None"]
    STATUSES = ["active", "active", "active", "on_hold", "completed", "cancelled"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    BUYERS = ["Al Noor Fashion", "Riyadh Apparel", "Gulf Garments", "Saudi Uniform Co.", "Desert Threads", "Modern Abaya", "Global Retail"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Fabric Types")
    def get_fabric_types(self):
        """Returns supported fabric types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fabric Types |
        """
        return list(self.FABRIC_TYPES)

    @keyword("Get Yarn Types")
    def get_yarn_types(self):
        """Returns supported yarn types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Yarn Types |
        """
        return list(self.YARN_TYPES)

    @keyword("Get Dye Types")
    def get_dye_types(self):
        """Returns supported textile dye classes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dye Types |
        """
        return list(self.DYE_TYPES)

    @keyword("Generate Fabric Roll")
    def generate_fabric_roll(self, fabric_type=None, color=None, width_cm=None, length_m=None, supplier=None):
        """Generates a fabric roll with composition, GSM, width, length, shade and quality.

        Arguments:
        - ``fabric_type`` (default ``None``): Optional fabric type override; a realistic value is chosen when omitted.
        - ``color`` (default ``None``): Optional color value; the default or a generated value is used when omitted.
        - ``width_cm`` (default ``None``): Optional width cm value; the default or a generated value is used when omitted.
        - ``length_m`` (default ``None``): Optional length m value; the default or a generated value is used when omitted.
        - ``supplier`` (default ``None``): Optional supplier value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``roll_id``, ``roll_number``, ``lot_number``, ``fabric_type``, ``composition``, ``weave_type``, ``gsm``, ``width_cm``, ``length_m``, ``weight_kg``, ``color``, ``color_code``, ``dye_lot``, ``shade``, ``defect_count``, ``defects``, ``defect_points``, ``quality_grade``, ``supplier``, ``warehouse``, ``location``, ``received_date``, ``price_per_meter``, ``currency``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Fabric Roll |
        """
        fabric_type = fabric_type or random.choice(self.FABRIC_TYPES)
        if fabric_type not in self.FABRIC_TYPES:
            raise ValueError(f"Unsupported fabric_type '{fabric_type}'")
        color = color or random.choice(self.COLORS)
        width = int(width_cm) if width_cm is not None else random.choice([110, 140, 150, 160, 180, 220, 280])
        length = float(length_m) if length_m is not None else round(random.uniform(20, 250), 1)
        defects = random.sample([d for d in self.DEFECTS if d != "None"], k=min(len([d for d in self.DEFECTS if d != "None"]), random.randint(0, 3)))
        defect_points = len(defects) * random.randint(1, 4)
        grade = "A" if defect_points <= 4 else ("B" if defect_points <= 10 else "C")
        composition = random.choice([f"100% {fabric_type}", f"60% {fabric_type} 40% Polyester", f"80% {fabric_type} 20% Viscose", f"95% {fabric_type} 5% Lycra", "50% Cotton 50% Polyester"])
        return {
            "roll_id": f"roll_{secrets.token_hex(4)}",
            "roll_number": f"FR-{random.randint(100000, 999999)}",
            "lot_number": f"LOT-{random.randint(10000, 99999)}",
            "fabric_type": fabric_type,
            "composition": composition,
            "weave_type": random.choice(self.WEAVE_TYPES),
            "gsm": random.choice([110, 130, 150, 170, 190, 210, 240, 280, 320, 380]),
            "width_cm": width,
            "length_m": length,
            "weight_kg": round(length * width / 100.0 * random.uniform(0.0008, 0.0022), 2),
            "color": color,
            "color_code": f"#{secrets.token_hex(3).upper()}",
            "dye_lot": f"DL-{random.randint(1000, 9999)}",
            "shade": random.choice(["A", "B", "C", "Standard", "Slightly lighter", "Slightly darker"]),
            "defect_count": len(defects),
            "defects": defects,
            "defect_points": defect_points,
            "quality_grade": grade,
            "supplier": supplier or random.choice(["Saudi Textile Mills", "Gulf Fabrics", "Al Noor Textiles", "Desert Weaving Co.", "Ajlan & Bros", "Imported - Turkey", "Imported - China"]),
            "warehouse": random.choice(["Riyadh Main Warehouse", "Dammam Warehouse", "Jeddah Port Store", "Factory Store"]),
            "location": f"Aisle {random.choice(['A', 'B', 'C', 'D'])}-Rack {random.randint(1, 30)}-Bin {random.randint(1, 9)}",
            "received_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "price_per_meter": round(random.uniform(8, 120), 2),
            "currency": "SAR",
            "status": random.choice(["available", "available", "available", "reserved", "quarantined", "used", "rejected"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 120))),
        }

    @keyword("Generate Yarn Lot")
    def generate_yarn_lot(self, yarn_type=None, color=None, weight_kg=None, count=None, supplier=None):
        """Generates a yarn lot with count/Ne, fiber, spools, weight and certificate.

        Arguments:
        - ``yarn_type`` (default ``None``): Optional yarn type override; a realistic value is chosen when omitted.
        - ``color`` (default ``None``): Optional color value; the default or a generated value is used when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``count`` (default ``None``): Number of items to generate or process.
        - ``supplier`` (default ``None``): Optional supplier value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``lot_id``, ``lot_number``, ``yarn_type``, ``count_ne``, ``fiber``, ``color``, ``color_code``, ``weight_kg``, ``spool_count``, ``spool_weight_kg``, ``moisture_percent``, ``tenacity_cn_tex``, ``hairiness``, ``evenness``, ``supplier``, ``price_per_kg``, ``total_cost``, ``currency``, ``certificate_number``, ``received_date``, ``warehouse_location``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Yarn Lot |
        """
        yarn_type = yarn_type or random.choice(self.YARN_TYPES)
        if yarn_type not in self.YARN_TYPES:
            raise ValueError(f"Unsupported yarn_type '{yarn_type}'")
        color = color or random.choice(self.COLORS)
        weight = round(float(weight_kg), 2) if weight_kg is not None else round(random.uniform(100, 3000), 1)
        count_value = str(count) if count is not None else random.choice(["20s", "24s", "30s", "32s", "40s", "50s", "60s", "20/1", "30/1", "150D"])
        spool_weight = random.choice([1.5, 2.0, 2.5, 5.0])
        return {
            "lot_id": f"ylot_{secrets.token_hex(4)}",
            "lot_number": f"Y-{random.randint(100000, 999999)}",
            "yarn_type": yarn_type,
            "count_ne": count_value,
            "fiber": random.choice(["Cotton", "Polyester", "Linen", "Wool", "Viscose", "Acrylic", "Cotton/Poly Blend"]),
            "color": color,
            "color_code": f"#{secrets.token_hex(3).upper()}",
            "weight_kg": weight,
            "spool_count": max(1, int(weight / spool_weight)),
            "spool_weight_kg": spool_weight,
            "moisture_percent": round(random.uniform(5.0, 9.5), 1),
            "tenacity_cn_tex": round(random.uniform(12, 35), 1),
            "hairiness": random.choice(["low", "medium", "high"]),
            "evenness": random.choice(["excellent", "good", "good", "fair"]),
            "supplier": supplier or random.choice(["Saudi Spinning Co.", "Gulf Yarns", "Al Noor Spinning", "Turkish Yarn Co.", "Indian Mills"]),
            "price_per_kg": round(random.uniform(12, 85), 2),
            "total_cost": round(weight * random.uniform(12, 85), 2),
            "currency": "SAR",
            "certificate_number": f"YC-{random.randint(10000, 99999)}",
            "received_date": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "warehouse_location": f"Yarn Store - Rack {random.randint(1, 20)}",
            "status": random.choice(["available", "available", "available", "reserved", "in_use", "rejected"]),
            "notes": random.choice(["", "Good evenness lab result", "Slight shade variation", "Preferred for next order", "Moisture above standard"]),
        }

    @keyword("Generate Textile Production Order")
    def generate_textile_production_order(self, buyer=None, fabric_type=None, quantity_m=None, style=None, status=None):
        """Generates a textile production order with buyer, specs, pricing and stage.

        Arguments:
        - ``buyer`` (default ``None``): Optional commodity buyer override.
        - ``fabric_type`` (default ``None``): Optional fabric type override; a realistic value is chosen when omitted.
        - ``quantity_m`` (default ``None``): Optional quantity m value; the default or a generated value is used when omitted.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``po_number``, ``buyer``, ``style``, ``garment_type``, ``fabric_type``, ``composition``, ``gsm``, ``color``, ``quantity_m``, ``quantity_pieces``, ``unit_price``, ``subtotal``, ``vat``, ``total``, ``currency``, ``order_date``, ``due_date``, ``days_until_due``, ``production_stage``, ``progress_percent``, ``assigned_factory``, ``machines_assigned``, ``qc_required``, ``sample_approved``, ``priority``, ``status``, ``merchandiser``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Textile Production Order |
        """
        fabric_type = fabric_type or random.choice(self.FABRIC_TYPES)
        buyer = buyer or random.choice(self.BUYERS)
        quantity = float(quantity_m) if quantity_m is not None else random.choice([500, 1000, 3000, 5000, 10000, 25000])
        unit_price = round(random.uniform(8, 95), 2)
        subtotal = round(quantity * unit_price, 2)
        vat = round(subtotal * 0.15, 2)
        now = self._now()
        due = now.date() + timedelta(days=random.choice([7, 14, 21, 30, 45, 60]))
        return {
            "order_id": f"tpo_{secrets.token_hex(5)}",
            "order_number": f"TPO-{now.year}-{random.randint(10000, 99999)}",
            "po_number": f"PO-{random.randint(100000, 999999)}",
            "buyer": buyer,
            "style": style or f"{random.choice(['Classic', 'Slim', 'Relaxed', 'Premium', 'Uniform', 'Formal'])} {random.choice(['Thobe', 'Abaya', 'Shirt', 'Dress', 'Trousers', 'Jacket', 'Uniform'])}",
            "garment_type": random.choice(["Thobe", "Abaya", "Shirt", "Dress", "Trousers", "Jacket", "Uniform", "Home Textile"]),
            "fabric_type": fabric_type,
            "composition": random.choice([f"100% {fabric_type}", f"65% {fabric_type} 35% Polyester", f"95% {fabric_type} 5% Elastane"]),
            "gsm": random.choice([120, 150, 170, 190, 220, 260]),
            "color": random.choice(self.COLORS),
            "quantity_m": quantity,
            "quantity_pieces": int(quantity / random.uniform(1.2, 2.5)),
            "unit_price": unit_price,
            "subtotal": subtotal,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "order_date": now.date().isoformat(),
            "due_date": due.isoformat(),
            "days_until_due": (due - now.date()).days,
            "production_stage": random.choice(self.ORDER_STAGES),
            "progress_percent": random.choice([0, 0, 10, 25, 50, 75, 90, 100]),
            "assigned_factory": random.choice(["Factory 1 - Riyadh", "Factory 2 - Dammam", "Factory 3 - Jeddah", "Partner Mill - Turkey", "Partner Mill - China"]),
            "machines_assigned": random.randint(1, 12),
            "qc_required": random.choice([True, True, True, False]),
            "sample_approved": random.choice([True, True, False]),
            "priority": random.choice(["low", "normal", "normal", "high", "urgent"]),
            "status": status or random.choice(self.STATUSES),
            "merchandiser": f"merch_{secrets.token_hex(3)}",
            "notes": random.choice(["", "Shipment split into two batches", "Buyer requires lab test report", "Use approved dye lot only", "Export documents required"]),
            "created_at": self._iso(now),
        }

    @keyword("Generate Dye Batch")
    def generate_dye_batch(self, fabric_type=None, color=None, dye_type=None, temperature_c=None):
        """Generates a dye batch with recipe chemicals, shade standard, approval and status.

        Arguments:
        - ``fabric_type`` (default ``None``): Optional fabric type override; a realistic value is chosen when omitted.
        - ``color`` (default ``None``): Optional color value; the default or a generated value is used when omitted.
        - ``dye_type`` (default ``None``): Optional dye type override; a realistic value is chosen when omitted.
        - ``temperature_c`` (default ``None``): Optional temperature c value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_number``, ``fabric_type``, ``fabric_weight_kg``, ``color``, ``color_code``, ``dye_type``, ``recipe_chemicals``, ``liquor_ratio``, ``temperature_c``, ``duration_minutes``, ``ph``, ``shade_standard``, ``lab_dip_approved``, ``shade_result``, ``colorfastness_wash``, ``colorfastness_rub``, ``operator``, ``machine``, ``started_at``, ``finished_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dye Batch |
        """
        fabric_type = fabric_type or random.choice(self.FABRIC_TYPES)
        color = color or random.choice(self.COLORS)
        dye_type = dye_type or random.choice(self.DYE_TYPES)
        if dye_type not in self.DYE_TYPES:
            raise ValueError(f"Unsupported dye_type '{dye_type}'")
        temp = int(temperature_c) if temperature_c is not None else random.choice([60, 80, 95, 110, 130])
        duration = random.randint(30, 240)
        chemicals = [
            {"name": random.choice(["Reactive Red 3BS", "Disperse Blue 60", "Direct Yellow 4", "Acid Red 18", "Vat Blue 1"]), "percent": round(random.uniform(0.5, 6.0), 2)},
            {"name": random.choice(["Sodium Chloride", "Sodium Carbonate", "Acetic Acid", "Caustic Soda", "Leveling Agent"]), "percent": round(random.uniform(0.5, 8.0), 2)},
            {"name": random.choice(["Soap", "Softener", "Sequestering Agent", "Fixative"]), "percent": round(random.uniform(0.2, 2.5), 2)},
        ]
        now = self._now()
        return {
            "batch_id": f"dye_{secrets.token_hex(4)}",
            "batch_number": f"DB-{now.year}-{random.randint(1000, 9999)}",
            "fabric_type": fabric_type,
            "fabric_weight_kg": round(random.uniform(50, 1500), 1),
            "color": color,
            "color_code": f"#{secrets.token_hex(3).upper()}",
            "dye_type": dye_type,
            "recipe_chemicals": chemicals,
            "liquor_ratio": f"1:{random.choice([6, 8, 10, 12, 15, 20])}",
            "temperature_c": temp,
            "duration_minutes": duration,
            "ph": round(random.uniform(4.0, 11.0), 1),
            "shade_standard": random.choice(["D65", "TL84", "CWF", "A", "UV"]),
            "lab_dip_approved": random.choice([True, True, False]),
            "shade_result": random.choice(["match", "match", "match", "slightly_light", "slightly_dark", "reddish", "yellowish", "mismatch"]),
            "colorfastness_wash": random.choice(["4-5", "4", "3-4", "3"]),
            "colorfastness_rub": random.choice(["4-5", "4", "3-4"]),
            "operator": f"op_{secrets.token_hex(3)}",
            "machine": random.choice(["Dyeing Machine 1", "Dyeing Machine 2", "Dyeing Machine 3", "Sample Dyeing Machine"]),
            "started_at": self._iso(now - timedelta(hours=random.randint(1, 72))),
            "finished_at": self._iso(now - timedelta(hours=random.randint(0, 24))),
            "status": random.choice(["planned", "in_progress", "completed", "completed", "rework", "failed"]),
            "notes": random.choice(["", "Add leveling agent slowly", "Rinse twice", "Check shade after 30 minutes", "Re-dye required"]),
        }

    @keyword("Generate Weaving Machine")
    def generate_weaving_machine(self, machine_type=None, machine_number=None, status=None):
        """Generates a weaving machine record with speed, efficiency, beam and maintenance.

        Arguments:
        - ``machine_type`` (default ``None``): Optional machine type override; a realistic value is chosen when omitted.
        - ``machine_number`` (default ``None``): Optional machine number value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``machine_id``, ``machine_number``, ``machine_type``, ``model``, ``manufacturer``, ``year_installed``, ``width_cm``, ``speed_rpm``, ``efficiency_percent``, ``current_fabric``, ``current_order``, ``warp_beam``, ``warp_remaining_m``, ``shift``, ``operator``, ``running_hours``, ``last_maintenance_date``, ``next_maintenance_date``, ``power_kw``, ``status``, ``updated_at``.

        Example:
        | ${result}= | Generate Weaving Machine |
        """
        machine_type = machine_type or random.choice(self.MACHINE_TYPES)
        if machine_type not in self.MACHINE_TYPES:
            raise ValueError(f"Unsupported machine_type '{machine_type}'")
        number = str(machine_number) if machine_number is not None else f"M-{random.randint(1, 120):03d}"
        now = self._now()
        return {
            "machine_id": f"mch_{secrets.token_hex(4)}",
            "machine_number": number,
            "machine_type": machine_type,
            "model": random.choice(["Toyota JAT810", "Tsudakoma ZAX", "Picanol OmniPlus", "Dornier P2", "Itema R9500", "Santoni Circular", "Monforts Stenter"]),
            "manufacturer": random.choice(["Toyota", "Tsudakoma", "Picanol", "Dornier", "Itema", "Santoni", "Monforts"]),
            "year_installed": random.randint(2005, 2024),
            "width_cm": random.choice([150, 160, 180, 190, 220, 280, 340]),
            "speed_rpm": random.randint(300, 1200),
            "efficiency_percent": round(random.uniform(55, 98), 1),
            "current_fabric": random.choice(self.FABRIC_TYPES),
            "current_order": f"TPO-{date.today().year}-{random.randint(10000, 99999)}",
            "warp_beam": f"WB-{random.randint(1000, 9999)}",
            "warp_remaining_m": random.randint(0, 5000),
            "shift": random.choice(["Morning", "Evening", "Night"]),
            "operator": f"op_{secrets.token_hex(3)}",
            "running_hours": random.randint(100, 45000),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "next_maintenance_date": (date.today() + timedelta(days=random.randint(1, 90))).isoformat(),
            "power_kw": round(random.uniform(3.5, 45), 1),
            "status": status or random.choice(self.MACHINE_STATUSES),
            "updated_at": self._iso(now),
        }

    @keyword("Generate Textile Quality Inspection")
    def generate_textile_quality_inspection(self, order=None, roll=None, inspector_name=None, status=None):
        """Generates a textile quality inspection with defect points, grade and decision.

        Arguments:
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``roll`` (default ``None``): Optional roll value; the default or a generated value is used when omitted.
        - ``inspector_name`` (default ``None``): Optional inspector name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_number``, ``order_id``, ``order_number``, ``roll_id``, ``roll_number``, ``fabric_type``, ``color``, ``inspected_length_m``, ``inspected_width_cm``, ``defects``, ``defect_count``, ``defect_points``, ``max_allowed_points``, ``points_per_100_sqm``, ``grade``, ``passed``, ``decision``, ``shrinkage_percent``, ``colorfastness``, ``fabric_hand``, ``inspector_name``, ``inspected_at``, ``status``, ``remarks``.

        Example:
        | ${result}= | Generate Textile Quality Inspection |
        """
        roll = roll or self.generate_fabric_roll()
        order = order or self.generate_textile_production_order(fabric_type=roll.get("fabric_type"))
        defect_list = random.sample([d for d in self.DEFECTS if d != "None"], k=min(len([d for d in self.DEFECTS if d != "None"]), random.randint(0, 3)))
        points = len(defect_list) * random.randint(1, 4)
        max_points = random.choice([10, 15, 20, 25])
        passed = points <= max_points
        now = self._now()
        return {
            "inspection_id": f"qci_{secrets.token_hex(4)}",
            "inspection_number": f"QC-{random.randint(100000, 999999)}",
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "roll_id": roll.get("roll_id"),
            "roll_number": roll.get("roll_number"),
            "fabric_type": roll.get("fabric_type", order.get("fabric_type")),
            "color": roll.get("color", order.get("color")),
            "inspected_length_m": roll.get("length_m", random.randint(20, 200)),
            "inspected_width_cm": roll.get("width_cm", 150),
            "defects": defect_list,
            "defect_count": len(defect_list),
            "defect_points": points,
            "max_allowed_points": max_points,
            "points_per_100_sqm": round(points / max(1.0, float(roll.get("length_m", 100)) * float(roll.get("width_cm", 150)) / 100.0) * 100.0, 2),
            "grade": "A" if points <= 4 else ("B" if points <= 10 else "C"),
            "passed": passed,
            "decision": "accept" if passed else random.choice(["reject", "rework", "second_quality", "concession"]),
            "shrinkage_percent": round(random.uniform(0.5, 5.5), 1),
            "colorfastness": random.choice(["4-5", "4", "3-4", "3"]),
            "fabric_hand": random.choice(["soft", "medium", "stiff"]),
            "inspector_name": inspector_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "inspected_at": self._iso(now - timedelta(hours=random.randint(1, 120))),
            "status": status or ("completed" if passed else random.choice(["completed", "rework_required", "rejected"])),
            "remarks": random.choice(["", "Minor shading at end", "Within buyer tolerance", "Rework required at dyeing", "Special concession approved"]),
        }

    @keyword("Generate Garment Sample")
    def generate_garment_sample(self, buyer=None, style=None, fabric_type=None, size=None, status=None):
        """Generates a garment sample/prototype with size, color, approval and due date.

        Arguments:
        - ``buyer`` (default ``None``): Optional commodity buyer override.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``fabric_type`` (default ``None``): Optional fabric type override; a realistic value is chosen when omitted.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sample_id``, ``sample_number``, ``buyer``, ``style``, ``garment_type``, ``size``, ``color``, ``fabric_type``, ``fabric_gsm``, ``sample_type``, ``quantity``, ``requested_date``, ``due_date``, ``days_until_due``, ``patterns_made``, ``trims_included``, ``measurements_checked``, ``approved``, ``approved_by``, ``revision_number``, ``comments``, ``status``, ``currency``, ``sample_cost``.

        Example:
        | ${result}= | Generate Garment Sample |
        """
        buyer = buyer or random.choice(self.BUYERS)
        style = style or f"{random.choice(['Classic', 'Modern', 'Slim', 'Premium', 'Signature'])} {random.choice(['Thobe', 'Abaya', 'Shirt', 'Dress', 'Jacket', 'Uniform'])}"
        fabric_type = fabric_type or random.choice(self.FABRIC_TYPES)
        size = size or random.choice(["XS", "S", "M", "L", "XL", "XXL", "36", "38", "40", "42", "44"])
        now = self._now()
        due = now.date() + timedelta(days=random.choice([2, 5, 7, 10, 14, 21]))
        return {
            "sample_id": f"smp_{secrets.token_hex(4)}",
            "sample_number": f"GS-{random.randint(100000, 999999)}",
            "buyer": buyer,
            "style": style,
            "garment_type": random.choice(["Thobe", "Abaya", "Shirt", "Dress", "Trousers", "Jacket", "Uniform"]),
            "size": size,
            "color": random.choice(self.COLORS),
            "fabric_type": fabric_type,
            "fabric_gsm": random.choice([120, 150, 170, 190, 220, 260]),
            "sample_type": random.choice(["Proto Sample", "Fit Sample", "Size Set", "Pre-Production Sample", "Shipment Sample", "Photo Sample"]),
            "quantity": random.choice([1, 2, 3, 5]),
            "requested_date": (now.date() - timedelta(days=random.randint(0, 20))).isoformat(),
            "due_date": due.isoformat(),
            "days_until_due": (due - now.date()).days,
            "patterns_made": random.choice([True, True, False]),
            "trims_included": random.choice(["Buttons, zipper, labels", "Basic trims", "All trims + packaging", "Fabric only"]),
            "measurements_checked": random.choice([True, True, False]),
            "approved": random.choice([True, False, None]),
            "approved_by": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura'])} {random.choice(['Al-Harbi', 'Al-Qahtani'])}" if random.random() < 0.5 else None,
            "revision_number": random.randint(1, 5),
            "comments": random.choice(["", "Sleeve length needs adjustment", "Approve for production", "Color shade too dark", "Use softer interfacing", "Fit approved"]),
            "status": status or random.choice(["requested", "in_progress", "sent", "approved", "approved", "rejected", "revision_required"]),
            "currency": "SAR",
            "sample_cost": round(random.uniform(80, 1200), 2),
        }
