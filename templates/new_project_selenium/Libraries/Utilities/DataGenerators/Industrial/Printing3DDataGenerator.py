import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class Printing3DDataGenerator:
    """
    Robot Framework library for 3D-printing/additive-manufacturing test data:
    3D printers, filaments, resin materials, print jobs, models, maintenance,
    orders and quotes.

    Examples:
    | ${printer}= | Generate 3D Printer | technology="FDM" |
    | ${job}= | Generate Print Job | printer=${printer} |
    | ${order}= | Generate 3D Print Order | items_count=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TECHNOLOGIES = ["FDM", "SLA", "DLP", "MSLA", "SLS", "MJF", "DMLS", "PolyJet", "Binder Jetting", "FDM High-Temp"]
    PRINTER_BRANDS = ["Bambu Lab", "Prusa", "Creality", "UltiMaker", "Formlabs", "ELEGOO", "Anycubic", "Raise3D", "Markforged", "HP", "EOS", "3D Systems"]
    PRINTER_MODELS = ["X1 Carbon", "P1S", "MK4", "K1 Max", "Ender 3 V3", "S5", "Form 3+", "Form 4", "Saturn 4 Ultra", "Pro3", "Mark Two", "MJF 5200", "M 290"]
    FILAMENT_TYPES = ["PLA", "PETG", "ABS", "ASA", "TPU", "Nylon", "PC", "PLA-CF", "PETG-CF", "PVA", "HIPS", "Wood Fill", "Metal Fill", "Glow in the Dark"]
    RESIN_TYPES = ["Standard Grey", "Standard Clear", "Tough", "Flexible", "Castable Wax", "Dental Model", "Dental Surgical Guide", "High Temp", "Water-Washable", "Biocompatible"]
    POWDER_TYPES = ["PA12", "PA11", "TPU Powder", "Alumide", "Glass-Filled PA", "Stainless Steel 316L", "Titanium Ti64", "Aluminum AlSi10Mg", "Cobalt Chrome"]
    COLORS = ["Black", "White", "Grey", "Red", "Blue", "Green", "Yellow", "Orange", "Silver", "Gold", "Clear", "Natural"]
    PRINT_STATUSES = ["queued", "slicing", "queued", "printing", "printing", "paused", "post_processing", "completed", "completed", "failed", "cancelled"]
    MODEL_CATEGORIES = ["Prototype", "Spare Part", "Miniature", "Product Design", "Architectural Model", "Medical Model", "Jewelry Pattern", "Education", "Tool", "Art", "Functional Part", "Enclosure"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    MODEL_NAMES = ["Phone Stand", "Gear Bracket", "Robot Arm Joint", "Architectural Massing Model", "Drone Frame", "Custom Enclosure", "Vase", "Keychain Set", "Dental Model", "Jewelry Ring Pattern", "Miniature Castle", "Spare Knob", "Desk Organizer", "Camera Mount"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(Printing3DDataGenerator.FIRST_NAMES)} {random.choice(Printing3DDataGenerator.LAST_NAMES)}"

    @keyword("Get 3D Printing Technologies")
    def get_3d_printing_technologies(self):
        """Returns supported additive manufacturing technologies.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get 3D Printing Technologies |
        """
        return list(self.TECHNOLOGIES)

    @keyword("Get Filament Types")
    def get_filament_types(self):
        """Returns supported 3D printing filament materials.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Filament Types |
        """
        return list(self.FILAMENT_TYPES)

    @keyword("Generate 3D Printer")
    def generate_3d_printer(self, name=None, technology=None, brand=None, model=None, build_volume=None, status=None):
        """Generates a 3D printer with build volume, nozzle, materials, firmware and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``technology`` (default ``None``): Optional solar panel technology override.
        - ``brand`` (default ``None``): Optional brand override.
        - ``model`` (default ``None``): Optional model override.
        - ``build_volume`` (default ``None``): Optional build volume value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``printer_id``, ``printer_code``, ``name``, ``technology``, ``brand``, ``model``, ``serial_number``, ``build_volume``, ``layer_height_min_micron``, ``layer_height_typical_micron``, ``nozzle_diameter_mm``, ``nozzle_count``, ``nozzle_material``, ``heated_bed``, ``bed_max_temp_c``, ``max_extruder_temp_c``, ``enclosure``, ``light_source``, ``xy_resolution_micron``, ``laser_power_w``, ``heated_chamber``, ``chamber_max_temp_c``, ``supported_materials``, ``firmware``, ``firmware_version``, ``connectivity``, ``camera_monitoring``, ``auto_leveling``, ``power_consumption_w``, ``location``, ``purchase_date``, ``total_print_hours``, ``total_jobs``, ``last_maintenance_date``, ``next_maintenance_due``, ``nozzle_wear_percent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate 3D Printer |
        """
        technology = technology or random.choice(self.TECHNOLOGIES)
        if technology not in self.TECHNOLOGIES:
            raise ValueError(f"Unsupported technology '{technology}'")
        brand = brand or random.choice(self.PRINTER_BRANDS)
        model = model or random.choice(self.PRINTER_MODELS)
        is_resin = technology in ("SLA", "DLP", "MSLA")
        is_powder = technology in ("SLS", "MJF", "DMLS", "Binder Jetting")
        build = build_volume or (f"{random.randint(200, 400)} x {random.randint(200, 400)} x {random.randint(200, 500)} mm" if not is_powder else f"{random.randint(200, 800)} x {random.randint(200, 800)} x {random.randint(200, 600)} mm")
        return {
            "printer_id": f"prt_{secrets.token_hex(4)}",
            "printer_code": f"3DP-{random.randint(100, 999)}",
            "name": name or f"{brand} {model} {random.randint(1, 9)}",
            "technology": technology,
            "brand": brand,
            "model": model,
            "serial_number": f"SN-{secrets.token_hex(4).upper()}",
            "build_volume": build,
            "layer_height_min_micron": random.choice([10, 15, 20, 25, 50, 75, 100, 150]),
            "layer_height_typical_micron": random.choice([20, 50, 100, 150, 200, 250]),
            "nozzle_diameter_mm": random.choice([0.2, 0.25, 0.4, 0.4, 0.6, 0.8, 1.0]) if not is_resin and not is_powder else None,
            "nozzle_count": random.choice([1, 1, 2, 4]) if not is_resin and not is_powder else None,
            "nozzle_material": random.choice(["Brass", "Hardened Steel", "Ruby", "Stainless Steel"]) if not is_resin and not is_powder else None,
            "heated_bed": random.choice([True, True, False]) if technology in ("FDM", "FDM High-Temp") else None,
            "bed_max_temp_c": random.choice([60, 80, 100, 110, 120, 140]) if technology in ("FDM", "FDM High-Temp") else None,
            "max_extruder_temp_c": random.choice([250, 280, 300, 350, 420, 500]) if technology in ("FDM", "FDM High-Temp") else None,
            "enclosure": random.choice([True, True, False]) if technology in ("FDM", "FDM High-Temp") else True,
            "light_source": random.choice(["405nm LCD", "385nm DLP", "Laser 405nm", "None"]) if is_resin else None,
            "xy_resolution_micron": random.choice([25, 35, 50, 80, 100]) if is_resin else None,
            "laser_power_w": random.choice([30, 60, 200, 400, 700]) if technology in ("DMLS",) else None,
            "heated_chamber": is_powder or technology == "FDM High-Temp",
            "chamber_max_temp_c": random.choice([80, 120, 200, 500]) if is_powder or technology == "FDM High-Temp" else None,
            "supported_materials": random.sample(self.FILAMENT_TYPES, k=random.randint(2, 5)) if not is_resin and not is_powder else (random.sample(self.RESIN_TYPES, k=random.randint(2, 5)) if is_resin else random.sample(self.POWDER_TYPES, k=random.randint(1, 3))),
            "firmware": random.choice(["Marlin", "Klipper", "Prusa Firmware", "Bambu Firmware", "Repetier", "Proprietary", "PreForm"]),
            "firmware_version": f"{random.randint(1, 5)}.{random.randint(0, 9)}.{random.randint(0, 9)}",
            "connectivity": random.sample(["WiFi", "Ethernet", "USB", "SD Card", "Cloud"], k=random.randint(1, 3)),
            "camera_monitoring": random.choice([True, True, False]),
            "auto_leveling": random.choice([True, True, False]),
            "power_consumption_w": random.randint(120, 5000),
            "location": random.choice(["Print Farm A", "Print Farm B", "Prototyping Lab", "R&D Lab", "Dental Studio", "Classroom", "Workshop", "Clean Room"]),
            "purchase_date": (date.today() - timedelta(days=random.randint(30, 1800))).isoformat(),
            "total_print_hours": random.randint(10, 12000),
            "total_jobs": random.randint(0, 5000),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 60))).isoformat(),
            "next_maintenance_due": (date.today() + timedelta(days=random.randint(0, 60))).isoformat(),
            "nozzle_wear_percent": random.randint(0, 100) if not is_resin and not is_powder else None,
            "status": status or random.choice(["ready", "ready", "ready", "printing", "maintenance", "needs_calibration", "offline", "retired"]),
            "notes": random.choice(["", "Upgraded nozzle", "Enclosure filter replaced", "Needs bed mesh calibration", "Dedicated to PETG"]),
        }

    @keyword("Generate Filament Spool")
    def generate_filament_spool(self, material=None, color=None, weight_kg=None, brand=None, status=None):
        """Generates a filament/material spool with weight, remaining stock, drying and status.

        Arguments:
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``color`` (default ``None``): Optional color value; the default or a generated value is used when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``brand`` (default ``None``): Optional brand override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``spool_id``, ``spool_number``, ``brand``, ``material``, ``color``, ``color_code``, ``diameter_mm``, ``net_weight_kg``, ``remaining_weight_kg``, ``remaining_percent``, ``batch_number``, ``purchase_price``, ``cost_per_kg``, ``currency``, ``nozzle_temp_min_c``, ``nozzle_temp_max_c``, ``bed_temp_c``, ``enclosure_recommended``, ``hygroscopic``, ``dried``, ``last_dried_date``, ``storage``, ``spool_type``, ``vacuum_sealed``, ``status``, ``notes``, ``PLA``, ``PETG``, ``ABS``, ``ASA``, ``TPU``, ``Nylon``, ``PC``, ``PLA-CF``, ``PETG-CF``, ``PVA``, ``HIPS``, ``Wood Fill``, ``Metal Fill``, ``Glow in the Dark``.

        Example:
        | ${result}= | Generate Filament Spool |
        """
        material = material or random.choice(self.FILAMENT_TYPES)
        if material not in self.FILAMENT_TYPES:
            material = "PLA"
        color = color or random.choice(self.COLORS)
        brand = brand or random.choice(["eSun", "Prusament", "Bambu Lab", "Sunlu", "Overture", "Hatchbox", "Polymaker", "Local Brand"])
        weight = round(float(weight_kg), 2) if weight_kg is not None else random.choice([0.5, 0.75, 1.0, 1.0, 2.0, 2.5, 5.0])
        remaining = round(weight * random.uniform(0.0, 1.0), 2)
        return {
            "spool_id": f"spool_{secrets.token_hex(4)}",
            "spool_number": f"FLC-{random.randint(10000, 99999)}",
            "brand": brand,
            "material": material,
            "color": color,
            "color_code": f"#{secrets.token_hex(3).upper()}",
            "diameter_mm": 1.75 if random.random() < 0.8 else 2.85,
            "net_weight_kg": weight,
            "remaining_weight_kg": remaining,
            "remaining_percent": round(remaining * 100.0 / max(0.01, weight), 1),
            "batch_number": f"B-{random.randint(10000, 99999)}",
            "purchase_price": round(random.uniform(45, 400), 2),
            "cost_per_kg": 0.0,
            "currency": "SAR",
            "nozzle_temp_min_c": {"PLA": 190, "PETG": 220, "ABS": 230, "ASA": 230, "TPU": 200, "Nylon": 240, "PC": 260, "PLA-CF": 200, "PETG-CF": 230, "PVA": 190, "HIPS": 220, "Wood Fill": 190, "Metal Fill": 200, "Glow in the Dark": 200}.get(material, 200),
            "nozzle_temp_max_c": {"PLA": 220, "PETG": 250, "ABS": 260, "ASA": 260, "TPU": 230, "Nylon": 280, "PC": 300, "PLA-CF": 230, "PETG-CF": 260, "PVA": 210, "HIPS": 240, "Wood Fill": 220, "Metal Fill": 230, "Glow in the Dark": 220}.get(material, 250),
            "bed_temp_c": {"PLA": 60, "PETG": 80, "ABS": 100, "ASA": 100, "TPU": 50, "Nylon": 90, "PC": 110, "PLA-CF": 60, "PETG-CF": 80}.get(material, 60),
            "enclosure_recommended": material in ("ABS", "ASA", "Nylon", "PC", "PETG-CF"),
            "hygroscopic": material in ("Nylon", "TPU", "PETG", "PVA", "PC"),
            "dried": random.choice([True, True, False]),
            "last_dried_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat() if random.random() < 0.7 else None,
            "storage": random.choice(["Dry box 1", "Dry box 2", "Shelf A", "Shelf B", "AM 1", "AM 2", "Printer Dryer"]),
            "spool_type": random.choice(["Cardboard", "Plastic", "Refill", "AMS compatible"]),
            "vacuum_sealed": remaining >= weight and random.choice([True, True, False]),
            "status": status or ("out_of_stock" if remaining <= 0.02 else ("low" if remaining < 0.2 else random.choice(["available", "available", "available", "loaded", "reserved", "expired", "damaged"]))),
            "notes": random.choice(["", "Dried before storage", "Slight tangling", "Good layer adhesion", "Stringing observed"]),
        }

    @keyword("Generate 3D Model")
    def generate_3d_model(self, name=None, category=None, file_format=None, dimensions_mm=None, price=None, recommended_technology=None):
        """Generates a 3D model with category, format, dimensions, supports, print time and price.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``file_format`` (default ``None``): Optional file format value; the default or a generated value is used when omitted.
        - ``dimensions_mm`` (default ``None``): Optional dimensions mm value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``recommended_technology`` (default ``None``): Optional additive manufacturing technology override.

        Returns:
        Dictionary with keys: ``model_id``, ``model_code``, ``name``, ``category``, ``file_format``, ``file_size_mb``, ``dimensions_mm``, ``volume_cm3``, ``triangle_count``, ``watertight``, ``manifold``, ``needs_supports``, ``support_volume_percent``, ``recommended_material``, ``recommended_technology``, ``recommended_layer_height_micron``, ``infill_percent``, ``wall_count``, ``estimated_print_time_minutes``, ``estimated_material_g``, ``resolution_quality``, ``designer``, ``client``, ``license``, ``version``, ``price``, ``currency``, ``tags``, ``preview_image``, ``downloadable``, ``status``.

        Example:
        | ${result}= | Generate 3D Model |
        """
        category = category or random.choice(self.MODEL_CATEGORIES)
        if category not in self.MODEL_CATEGORIES:
            category = random.choice(self.MODEL_CATEGORIES)
        name = name or random.choice(self.MODEL_NAMES)
        file_format = file_format or random.choice(["STL", "OBJ", "3MF", "STEP", "IGES", "AMF", "GCODE"])
        if dimensions_mm:
            dims = dimensions_mm
        else:
            dims = {"x": round(random.uniform(10, 250), 1), "y": round(random.uniform(10, 250), 1), "z": round(random.uniform(5, 200), 1)}
        volume_cm3 = round(dims["x"] * dims["y"] * dims["z"] / 1000.0 * random.uniform(0.05, 0.4), 2)
        model_price = round(float(price), 2) if price is not None else round(random.uniform(0, 450), 2)
        return {
            "model_id": f"mdl_{secrets.token_hex(4)}",
            "model_code": f"MD-{random.randint(10000, 99999)}",
            "name": name,
            "category": category,
            "file_format": file_format,
            "file_size_mb": round(random.uniform(0.2, 450), 2),
            "dimensions_mm": dims,
            "volume_cm3": volume_cm3,
            "triangle_count": random.randint(500, 5000000),
            "watertight": random.choice([True, True, False]),
            "manifold": random.choice([True, True, False]),
            "needs_supports": random.choice([True, True, False]),
            "support_volume_percent": random.randint(0, 35),
            "recommended_material": random.choice(self.FILAMENT_TYPES[:11]),
            "recommended_technology": recommended_technology or random.choice(["FDM", "FDM", "SLA", "SLS"]),
            "recommended_layer_height_micron": random.choice([50, 100, 150, 200]),
            "infill_percent": random.choice([10, 15, 20, 25, 40, 60, 100]),
            "wall_count": random.choice([2, 3, 4, 5]),
            "estimated_print_time_minutes": random.randint(15, 3600),
            "estimated_material_g": round(volume_cm3 * random.uniform(0.5, 1.2) * (random.choice([10, 20, 40, 100]) / 100.0) + 5, 1),
            "resolution_quality": random.choice(["Draft 0.28mm", "Standard 0.20mm", "Fine 0.12mm", "Ultra 0.08mm"]),
            "designer": self._person(),
            "client": random.choice(["Internal", "Client A", "Client B", "Student", "Dental Clinic", "Architecture Firm", "Startup"]),
            "license": random.choice(["Personal use", "Commercial use", "CC BY", "CC BY-NC", "Proprietary", "Open source"]),
            "version": f"v{random.randint(1, 5)}.{random.randint(0, 9)}",
            "price": model_price,
            "currency": "SAR",
            "tags": random.sample(["functional", "decorative", "prototype", "spare", "gift", "miniature", "medical", "architecture", "bracket", "enclosure"], k=random.randint(1, 3)),
            "preview_image": f"https://cdn.3dprint.example.com/models/{secrets.token_hex(4)}.png",
            "downloadable": random.choice([True, False]),
            "status": random.choice(["approved", "approved", "ready", "draft", "needs_repair", "rejected", "published"]),
        }

    @keyword("Generate Print Job")
    def generate_print_job(self, printer=None, model=None, material=None, quantity=None, status=None):
        """Generates a 3D print job with slicer settings, estimated/actual time, material and result.

        Arguments:
        - ``printer`` (default ``None``): Optional printer value; the default or a generated value is used when omitted.
        - ``model`` (default ``None``): Optional model override.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_number``, ``printer_id``, ``printer_name``, ``technology``, ``model_id``, ``model_name``, ``category``, ``material``, ``color``, ``quantity``, ``layer_height_micron``, ``infill_percent``, ``supports``, ``support_material``, ``raft``, ``brim_mm``, ``nozzle_temp_c``, ``bed_temp_c``, ``print_speed_mm_s``, ``slicer``, ``slicer_profile``, ``status``, ``priority``, ``queued_at``, ``started_at``, ``completed_at``, ``estimated_time_minutes``, ``actual_time_minutes``, ``estimated_material_g``, ``actual_material_g``, ``material_cost``, ``machine_cost``, ``labor_cost``, ``total_cost``, ``currency``, ``failure_reason``, ``post_processing``, ``quality_check``, ``operator``, ``notes``.

        Example:
        | ${result}= | Generate Print Job |
        """
        printer = printer or self.generate_3d_printer()
        model = model or self.generate_3d_model(recommended_technology=printer.get("technology"))
        technology = printer.get("technology", "FDM")
        is_resin = technology in ("SLA", "DLP", "MSLA")
        is_powder = technology in ("SLS", "MJF", "DMLS", "Binder Jetting")
        material = material or (random.choice(self.RESIN_TYPES) if is_resin else (random.choice(self.POWDER_TYPES) if is_powder else model.get("recommended_material", random.choice(self.FILAMENT_TYPES))))
        qty = int(quantity) if quantity is not None else random.choice([1, 1, 1, 2, 4, 8, 16, 50])
        status = status or random.choice(self.PRINT_STATUSES)
        est_minutes = int(model.get("estimated_print_time_minutes", 120)) * max(1, qty)
        actual_minutes = int(est_minutes * random.uniform(0.9, 1.3)) if status in ("completed", "failed") else None
        material_g = round(float(model.get("estimated_material_g", 25)) * qty, 1)
        material_cost = round(material_g / 1000.0 * random.uniform(80, 350), 2)
        machine_rate = round(random.uniform(5, 30), 2)
        machine_cost = round((actual_minutes or est_minutes) / 60.0 * machine_rate, 2)
        labor_cost = round(random.uniform(0, 120), 2)
        total_cost = round(material_cost + machine_cost + labor_cost, 2)
        start = self._now() - timedelta(hours=random.randint(1, 48))
        return {
            "job_id": f"job_{secrets.token_hex(5)}",
            "job_number": f"3DPJ-{start.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "printer_id": printer.get("printer_id"),
            "printer_name": printer.get("name"),
            "technology": technology,
            "model_id": model.get("model_id"),
            "model_name": model.get("name"),
            "category": model.get("category"),
            "material": material,
            "color": random.choice(self.COLORS) if not is_resin else random.choice(["Grey", "Clear", "White", "Black"]),
            "quantity": qty,
            "layer_height_micron": int(model.get("recommended_layer_height_micron", random.choice([50, 100, 150, 200]))),
            "infill_percent": int(model.get("infill_percent", random.choice([15, 20, 25, 40, 100]))),
            "supports": bool(model.get("needs_supports", random.choice([True, False]))),
            "support_material": random.choice(["Same as model", "PVA", "Breakaway", "Resin support", "None"]) if model.get("needs_supports", True) else "None",
            "raft": random.choice([False, False, True]),
            "brim_mm": random.choice([0, 0, 3, 5, 8]),
            "nozzle_temp_c": random.choice([200, 215, 230, 240, 260]) if not is_resin and not is_powder else None,
            "bed_temp_c": random.choice([50, 60, 70, 80, 100, 110]) if not is_resin and not is_powder else None,
            "print_speed_mm_s": random.choice([40, 60, 80, 100, 150, 200, 300]) if not is_resin and not is_powder else None,
            "slicer": random.choice(["Bambu Studio", "PrusaSlicer", "OrcaSlicer", "Cura", "Chitubox", "PreForm", "Netfabb", "Magics"]),
            "slicer_profile": random.choice(["Standard", "Fine", "Draft", "Strong", "Support Heavy", "Production"]),
            "status": status,
            "priority": random.choice(["low", "normal", "normal", "high", "rush"]),
            "queued_at": self._iso(start - timedelta(minutes=random.randint(1, 120))),
            "started_at": self._iso(start) if status not in ("queued", "slicing", "cancelled") else None,
            "completed_at": self._iso(start + timedelta(minutes=actual_minutes or est_minutes)) if status in ("completed",) else None,
            "estimated_time_minutes": est_minutes,
            "actual_time_minutes": actual_minutes,
            "estimated_material_g": material_g,
            "actual_material_g": round(material_g * random.uniform(0.95, 1.15), 1) if status in ("completed", "failed") else None,
            "material_cost": material_cost,
            "machine_cost": machine_cost,
            "labor_cost": labor_cost,
            "total_cost": total_cost,
            "currency": "SAR",
            "failure_reason": random.choice(["Spaghetti / layer shift", "Bed adhesion failure", "Nozzle clog", "Resin layer separation", "Warping", "Power loss", "Support failure", "Not applicable"]) if status == "failed" else None,
            "post_processing": random.sample(["Support removal", "Sanding", "Primer", "Paint", "Curing", "Polishing", "Annealing", "None"], k=random.randint(1, 3)),
            "quality_check": random.choice([True, True, None]),
            "operator": self._person(),
            "notes": random.choice(["", "Rush job for client", "Use new nozzle", "Check first layer", "Print bridged section slowly"]),
        }

    @keyword("Generate 3D Print Order")
    def generate_3d_print_order(self, customer_name=None, items_count=None, city=None, status=None):
        """Generates a 3D printing service order with items, quote, discount, VAT, shipping and total.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``company``, ``city``, ``delivery_address``, ``items``, ``items_count``, ``total_quantity``, ``subtotal``, ``discount``, ``shipping_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``rush_order``, ``rush_fee``, ``file_review_required``, ``files_approved``, ``delivery_method``, ``expected_delivery_date``, ``status``, ``sales_rep``, ``notes``.

        Example:
        | ${result}= | Generate 3D Print Order |
        """
        customer_name = customer_name or self._person()
        count = int(items_count) if items_count is not None else random.randint(1, 4)
        lines = []
        subtotal = 0.0
        for _ in range(count):
            model = self.generate_3d_model()
            job = self.generate_print_job(model=model)
            qty = random.randint(1, 5)
            unit = round(float(job.get("total_cost", 100)) * random.uniform(1.4, 2.5), 2)
            line = round(unit * qty, 2)
            subtotal += line
            lines.append({"model_name": model.get("name"), "category": model.get("category"), "technology": job.get("technology"), "material": job.get("material"), "quantity": qty, "unit_price": unit, "line_total": line, "estimated_days": random.choice([1, 2, 3, 5, 7])})
        subtotal = round(subtotal, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        shipping = random.choice([0.0, 0.0, 25.0, 50.0])
        vat = round((subtotal - discount + shipping) * 0.15, 2)
        today = date.today()
        city = city or random.choice(self.CITIES)
        return {
            "order_id": f"3dpo_{secrets.token_hex(5)}",
            "order_number": f"3DPO-{today.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "company": random.choice(["Individual", "Startup Lab", "Architecture Office", "Dental Clinic", "University", "Manufacturing Co.", "Design Studio"]),
            "city": city,
            "delivery_address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {city}",
            "items": lines,
            "items_count": len(lines),
            "total_quantity": sum(l["quantity"] for l in lines),
            "subtotal": subtotal,
            "discount": discount,
            "shipping_fee": shipping,
            "vat": vat,
            "total": round(subtotal - discount + shipping + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Bank Transfer", "Credit Card"]),
            "payment_status": random.choice(["paid", "paid", "pending", "partial"]),
            "rush_order": random.choice([False, False, False, True]),
            "rush_fee": round(random.uniform(0, 150), 2) if random.random() < 0.25 else 0.0,
            "file_review_required": random.choice([True, False]),
            "files_approved": random.choice([True, True, False]),
            "delivery_method": random.choice(["Pickup", "Courier", "Delivery", "Shipping"]),
            "expected_delivery_date": (today + timedelta(days=random.choice([1, 2, 3, 5, 7, 10]))).isoformat(),
            "status": status or random.choice(["new", "review", "quoted", "confirmed", "in_production", "in_production", "post_processing", "ready", "shipped", "delivered", "cancelled"]),
            "sales_rep": self._person(),
            "notes": random.choice(["", "Customer will supply own STL", "Layer lines must be minimal", "Food-safe material needed", "Rush before event", "Send progress photos"]),
        }

    @keyword("Generate Printer Maintenance")
    def generate_printer_maintenance(self, printer=None, maintenance_type=None, technician_name=None, status=None):
        """Generates a 3D printer maintenance record with tasks, parts, downtime and cost.

        Arguments:
        - ``printer`` (default ``None``): Optional printer value; the default or a generated value is used when omitted.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``technician_name`` (default ``None``): Optional technician name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``maintenance_number``, ``printer_id``, ``printer_code``, ``printer_name``, ``technology``, ``maintenance_type``, ``maintenance_date``, ``technician_name``, ``duration_minutes``, ``tasks``, ``parts_replaced``, ``firmware_before``, ``firmware_after``, ``labor_cost``, ``parts_cost``, ``total_cost``, ``currency``, ``downtime_hours``, ``calibration_print_done``, ``test_print_passed``, ``lint_dust_check_passed``, ``status``, ``next_maintenance_due``, ``notes``.

        Example:
        | ${result}= | Generate Printer Maintenance |
        """
        printer = printer or self.generate_3d_printer()
        maintenance_type = maintenance_type or random.choice(["Nozzle Cleaning", "Nozzle Replacement", "Bed Leveling", "Belt Tensioning", "Lubrication", "Fan Cleaning", "Hotend Replacement", "LCD Screen Replacement", "FEP Film Replacement", "Resin Vat Cleaning", "Firmware Update", "Full Preventive Service", "Heater Replacement"])
        day = date.today() - timedelta(days=random.randint(0, 30))
        duration = random.choice([15, 30, 45, 60, 120, 180, 240])
        labor = round(duration / 60.0 * random.uniform(80, 250), 2)
        parts_cost = round(random.uniform(0, 1200), 2)
        return {
            "maintenance_id": f"3dmt_{secrets.token_hex(4)}",
            "maintenance_number": f"3DM-{day.year}-{random.randint(1000, 9999)}",
            "printer_id": printer.get("printer_id"),
            "printer_code": printer.get("printer_code"),
            "printer_name": printer.get("name"),
            "technology": printer.get("technology"),
            "maintenance_type": maintenance_type,
            "maintenance_date": day.isoformat(),
            "technician_name": technician_name or self._person(),
            "duration_minutes": duration,
            "tasks": random.sample(["Inspect nozzle", "Clean hotend", "Level bed", "Tighten belts", "Lubricate rods", "Clean fans", "Check wiring", "Update firmware", "Calibrate extrusion", "Clean resin vat", "Replace FEP", "Inspect power supply"], k=random.randint(2, 5)),
            "parts_replaced": random.sample(["Nozzle 0.4mm", "Thermistor", "Heater cartridge", "FEP film", "Cooling fan", "Belt", "POM wheel", "LCD screen", "Build plate", "None"], k=random.randint(1, 2)),
            "firmware_before": printer.get("firmware_version"),
            "firmware_after": f"{random.randint(1, 6)}.{random.randint(0, 9)}.{random.randint(0, 9)}" if "Firmware" in maintenance_type else None,
            "labor_cost": labor,
            "parts_cost": parts_cost,
            "total_cost": round(labor + parts_cost, 2),
            "currency": "SAR",
            "downtime_hours": round(duration / 60.0 + random.uniform(0, 2), 1),
            "calibration_print_done": random.choice([True, True, False]),
            "test_print_passed": random.choice([True, True, None]),
            "lint_dust_check_passed": random.choice([True, True, False]) if printer.get("technology") == "FDM" else None,
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "needs_parts", "cancelled"]),
            "next_maintenance_due": (day + timedelta(days=random.choice([30, 60, 90, 180]))).isoformat(),
            "notes": random.choice(["", "Nozzle worn 40%", "Print quality improved", "Order spare nozzle", "Run test cube before production"]),
        }

    @keyword("Generate 3D Print Quote")
    def generate_3d_print_quote(self, customer_name=None, model=None, technology=None, material=None, quantity=None, status=None):
        """Generates a 3D printing quotation with material, machine time, labor, VAT and validity.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``model`` (default ``None``): Optional model override.
        - ``technology`` (default ``None``): Optional solar panel technology override.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``customer_name``, ``model_name``, ``category``, ``technology``, ``material``, ``color``, ``quantity``, ``layer_height_micron``, ``infill_percent``, ``supports_included``, ``material_cost``, ``machine_cost``, ``setup_cost``, ``post_processing_cost``, ``subtotal``, ``discount``, ``vat``, ``total``, ``unit_price``, ``currency``, ``lead_time_days``, ``rush_available``, ``rush_fee_percent``, ``file_review_included``, ``post_processing``, ``issue_date``, ``valid_until``, ``validity_days``, ``status``, ``prepared_by``, ``notes``.

        Example:
        | ${result}= | Generate 3D Print Quote |
        """
        customer_name = customer_name or self._person()
        technology = technology or random.choice(["FDM", "FDM", "SLA", "SLS"])
        model = model or self.generate_3d_model(recommended_technology=technology)
        if technology in ("SLA", "DLP", "MSLA"):
            material = material or random.choice(self.RESIN_TYPES)
        elif technology in ("SLS", "MJF", "DMLS"):
            material = material or random.choice(self.POWDER_TYPES)
        else:
            material = material or random.choice(self.FILAMENT_TYPES)
        qty = int(quantity) if quantity is not None else random.choice([1, 2, 5, 10, 25, 100])
        material_cost = round(random.uniform(10, 450) * qty, 2)
        machine_cost = round(random.uniform(15, 350) * qty, 2)
        setup_cost = round(random.uniform(0, 150), 2)
        post_cost = round(random.uniform(0, 200) * qty, 2)
        subtotal = round(material_cost + machine_cost + setup_cost + post_cost, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        today = date.today()
        validity = random.choice([7, 14, 30])
        return {
            "quote_id": f"3dpq_{secrets.token_hex(4)}",
            "quote_number": f"3DPQ-{today.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name,
            "model_name": model.get("name"),
            "category": model.get("category"),
            "technology": technology,
            "material": material,
            "color": random.choice(self.COLORS),
            "quantity": qty,
            "layer_height_micron": random.choice([50, 100, 150, 200]),
            "infill_percent": random.choice([15, 20, 30, 50, 100]),
            "supports_included": random.choice([True, True, False]),
            "material_cost": material_cost,
            "machine_cost": machine_cost,
            "setup_cost": setup_cost,
            "post_processing_cost": post_cost,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": round(subtotal - discount + vat, 2),
            "unit_price": round((subtotal - discount + vat) / qty, 2),
            "currency": "SAR",
            "lead_time_days": random.choice([1, 2, 3, 5, 7, 10, 14]),
            "rush_available": True,
            "rush_fee_percent": 25,
            "file_review_included": True,
            "post_processing": random.sample(["Support removal", "Sanding", "Primer", "Paint", "Curing", "Polishing", "None"], k=random.randint(1, 3)),
            "issue_date": today.isoformat(),
            "valid_until": (today + timedelta(days=validity)).isoformat(),
            "validity_days": validity,
            "status": status or random.choice(["draft", "sent", "sent", "accepted", "accepted", "rejected", "expired"]),
            "prepared_by": self._person(),
            "notes": random.choice(["", "File must be watertight", "Price excludes shipping", "Bulk discount applied", "Includes test print"]),
        }
