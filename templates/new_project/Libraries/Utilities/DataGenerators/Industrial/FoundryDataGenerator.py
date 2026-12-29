import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FoundryDataGenerator:
    """
    Robot Framework library for metal-foundry test data: foundries, furnaces,
    alloy batches, patterns, castings, customer orders, quality inspections,
    maintenance, certifications and invoices.

    Generators are dynamic, derive weights, yields, costs and totals from parent
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${foundry}= | Generate Foundry | city=Riyadh |
    | ${casting}= | Generate Foundry Casting | quantity=100 |
    | ${inspection}= | Generate Foundry Inspection | casting=${casting} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ALLOYS = ["Gray Iron", "Ductile Iron", "Carbon Steel", "Stainless Steel 304", "Stainless Steel 316", "Aluminum A356", "Bronze", "Brass", "Magnesium", "Zinc Alloy"]
    CASTING_PROCESSES = ["Sand Casting", "Investment Casting", "Die Casting", "Shell Molding", "Permanent Mold", "Lost Foam", "Centrifugal Casting", "Gravity Die Casting"]
    PART_TYPES = ["Pump Housing", "Valve Body", "Gearbox Cover", "Manifold", "Impeller", "Bracket", "Flange", "Engine Block", "Pipe Fitting", "Machine Base", "Bearing Cap"]
    INSPECTION_METHODS = ["Visual", "Dimensional", "X-Ray", "Ultrasonic", "Magnetic Particle", "Dye Penetrant", "Pressure Test", "Spectrometer"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Jubail", "Yanbu", "Qassim", "Makkah", "Madinah"]
    DISTRICTS = ["Industrial City", "Second Industrial City", "Al Malqa", "Al Olaya", "Port Area", "Al Hamra", "North District", "Logistics Zone"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    FOUNDRY_NAMES = ["Gulf Metal Casting", "Desert Foundry", "Saudi Precision Cast", "Iron Works", "Red Sea Foundry", "Modern Castings", "Prime Metals", "Industrial Melt"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(FoundryDataGenerator.FIRST_NAMES)} {random.choice(FoundryDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Foundry Alloys")
    def get_foundry_alloys(self):
        """Returns supported foundry alloys.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Foundry Alloys |
        """
        return list(self.ALLOYS)

    @keyword("Get Foundry Casting Processes")
    def get_foundry_casting_processes(self):
        """Returns supported metal casting processes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Foundry Casting Processes |
        """
        return list(self.CASTING_PROCESSES)

    @keyword("Generate Foundry")
    def generate_foundry(self, name=None, city=None, status=None, overrides=None):
        """Generates a metal foundry with furnaces, capacity, processes, alloys, certifications and services.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``foundry_id``, ``foundry_code``, ``name``, ``owner_name``, ``plant_manager``, ``quality_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``furnaces_count``, ``annual_capacity_tons``, ``monthly_capacity_tons``, ``processes``, ``alloys``, ``max_casting_weight_kg``, ``min_casting_weight_kg``, ``pattern_shop``, ``cnc_machining``, ``heat_treatment``, ``surface_treatment``, ``spectrometer_lab``, ``ndt_inspection``, ``sand_recycling``, ``certifications``, ``export_capable``, ``prototype_service``, ``staff_count``, ``operating_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Foundry |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.FOUNDRY_NAMES)} {city}"
        furnaces = random.randint(1, 10)
        record = {
            "foundry_id": f"fnd_{secrets.token_hex(4)}",
            "foundry_code": f"FND-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "plant_manager": self._person(),
            "quality_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Industrial Road 1', 'Industrial Road 2', 'Port Road', 'Metal Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"sales_{secrets.token_hex(3)}@foundry.example.sa",
            "website": f"https://www.foundry_{secrets.token_hex(2)}.example.sa",
            "furnaces_count": furnaces,
            "annual_capacity_tons": round(furnaces * random.uniform(800, 4500), 1),
            "monthly_capacity_tons": round(furnaces * random.uniform(70, 380), 1),
            "processes": random.sample(self.CASTING_PROCESSES, k=random.randint(2, 5)),
            "alloys": random.sample(self.ALLOYS, k=random.randint(3, 7)),
            "max_casting_weight_kg": round(random.uniform(50, 3500), 1),
            "min_casting_weight_kg": round(random.uniform(0.1, 2.0), 2),
            "pattern_shop": random.choice([True, True, False]),
            "cnc_machining": random.choice([True, True, False]),
            "heat_treatment": random.choice([True, True, False]),
            "surface_treatment": random.choice([True, False]),
            "spectrometer_lab": True,
            "ndt_inspection": random.choice([True, True, False]),
            "sand_recycling": random.choice([True, True, False]),
            "certifications": random.sample(["ISO 9001", "IATF 16949", "ISO 14001", "ISO 45001", "ASME", "API", "SASO"], k=random.randint(1, 4)),
            "export_capable": random.choice([True, False]),
            "prototype_service": random.choice([True, True, False]),
            "staff_count": random.randint(20, 600),
            "operating_hours": random.choice(["24/7", "07:00-17:00", "06:00-18:00", "Three shifts"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(5, 500),
            "currency": "SAR",
            "status": status or random.choice(["operational", "operational", "operational", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "High-volume production", "Prototype friendly", "Export quality", "NDT lab on site"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Foundry Furnace")
    def generate_foundry_furnace(self, foundry=None, furnace_type=None, capacity_kg=None, status=None, overrides=None):
        """Generates a foundry furnace with type, capacity, temperature, fuel, lining and service dates.

        Arguments:
        - ``foundry`` (default ``None``): Optional foundry value; the default or a generated value is used when omitted.
        - ``furnace_type`` (default ``None``): Optional furnace type override.
        - ``capacity_kg`` (default ``None``): Optional capacity kg value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``furnace_id``, ``furnace_code``, ``foundry_id``, ``foundry_name``, ``furnace_type``, ``capacity_kg``, ``max_temperature_c``, ``operating_temperature_c``, ``fuel``, ``power_kw``, ``lining_material``, ``lining_cycles``, ``melt_rate_kg_per_hour``, ``efficiency_percent``, ``emissions_system``, ``staff_assigned``, ``last_service_date``, ``next_service_date``, ``total_operating_hours``, ``foundry``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Foundry Furnace |
        """
        foundry = foundry or self.generate_foundry()
        furnace_type = furnace_type or random.choice(["Induction", "Electric Arc", "Cupola", "Crucible", "Reverberatory", "Muffle", "Resistance"])
        capacity = float(capacity_kg) if capacity_kg is not None else round(random.uniform(100, 12000), 1)
        last_service = self._now().date() - timedelta(days=random.randint(1, 200))
        record = {
            "furnace_id": f"fnf_{secrets.token_hex(4)}",
            "furnace_code": f"FRN-{random.randint(10, 99)}",
            "foundry_id": foundry.get("foundry_id"),
            "foundry_name": foundry.get("name"),
            "furnace_type": furnace_type,
            "capacity_kg": capacity,
            "max_temperature_c": random.choice([750, 850, 1200, 1400, 1550, 1650]),
            "operating_temperature_c": random.choice([700, 780, 1250, 1450, 1580]),
            "fuel": random.choice(["Electric", "Natural Gas", "Diesel", "Coke", "Induction"]),
            "power_kw": random.choice([100, 250, 500, 750, 1000, 2000, 3000]),
            "lining_material": random.choice(["Silica", "Alumina", "Magnesia", "Graphite", "Clay"]),
            "lining_cycles": random.randint(10, 500),
            "melt_rate_kg_per_hour": round(capacity * random.uniform(0.4, 1.5), 1),
            "efficiency_percent": round(random.uniform(55, 92), 1),
            "emissions_system": random.choice(["Baghouse", "Scrubber", "Cyclone", "Natural draft"]),
            "staff_assigned": random.randint(2, 14),
            "last_service_date": last_service.isoformat(),
            "next_service_date": (last_service + timedelta(days=random.choice([30, 60, 90, 180]))).isoformat(),
            "total_operating_hours": random.randint(100, 20000),
            "foundry": foundry,
            "status": status or random.choice(["running", "running", "running", "idle", "scheduled_maintenance", "repair", "offline"]),
            "notes": random.choice(["", "New lining", "High efficiency", "Backup furnace", "Monitor temperature"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Foundry Alloy Batch")
    def generate_foundry_alloy_batch(self, foundry=None, furnace=None, alloy=None, weight_kg=None, status=None, overrides=None):
        """Generates a melt/alloy batch with heat number, charge weight, temperature, cost and chemistry.

        Arguments:
        - ``foundry`` (default ``None``): Optional foundry value; the default or a generated value is used when omitted.
        - ``furnace`` (default ``None``): Optional furnace value; the default or a generated value is used when omitted.
        - ``alloy`` (default ``None``): Optional alloy value; the default or a generated value is used when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``batch_id``, ``heat_number``, ``foundry_id``, ``foundry_name``, ``furnace_id``, ``furnace_code``, ``alloy``, ``weight_kg``, ``charge_materials``, ``melt_temperature_c``, ``melt_duration_minutes``, ``energy_kwh``, ``cost_per_kg``, ``total_cost``, ``chemistry``, ``spectrometer_checked``, ``operator_name``, ``foundry``, ``furnace``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Foundry Alloy Batch |
        """
        foundry = foundry or self.generate_foundry()
        furnace = furnace or self.generate_foundry_furnace(foundry=foundry)
        alloy = alloy or random.choice(foundry.get("alloys", self.ALLOYS))
        weight = float(weight_kg) if weight_kg is not None else round(min(float(furnace.get("capacity_kg", 1000.0)), random.uniform(100, 3000)), 1)
        cost_per_kg = round(random.uniform(3.5, 28.0), 2)
        day = self._date_from_days(0)
        record = {
            "batch_id": f"fnb_{secrets.token_hex(4)}",
            "heat_number": f"HEAT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "foundry_id": foundry.get("foundry_id"),
            "foundry_name": foundry.get("name"),
            "furnace_id": furnace.get("furnace_id"),
            "furnace_code": furnace.get("furnace_code"),
            "alloy": alloy,
            "weight_kg": weight,
            "charge_materials": random.sample(["Pig iron", "Steel scrap", "Aluminum ingot", "Silicon", "Magnesium", "Copper", "Brass ingot", "Returns"], k=random.randint(2, 5)),
            "melt_temperature_c": int(furnace.get("operating_temperature_c", 1450) or 1450),
            "melt_duration_minutes": random.randint(30, 240),
            "energy_kwh": round(weight * random.uniform(0.4, 1.2), 1),
            "cost_per_kg": cost_per_kg,
            "total_cost": round(weight * cost_per_kg, 2),
            "chemistry": {
                "carbon_percent": round(random.uniform(0.1, 4.2), 2),
                "silicon_percent": round(random.uniform(0.2, 3.0), 2),
                "manganese_percent": round(random.uniform(0.2, 1.8), 2),
                "sulfur_percent": round(random.uniform(0.01, 0.15), 3),
                "phosphorus_percent": round(random.uniform(0.01, 0.2), 3),
            },
            "spectrometer_checked": random.choice([True, True, False]),
            "operator_name": self._person(),
            "foundry": foundry,
            "furnace": furnace,
            "currency": foundry.get("currency", "SAR"),
            "status": status or random.choice(["planned", "melting", "tapping", "ready", "ready", "ready", "rejected"]),
            "notes": random.choice(["", "Chemistry approved", "Low sulfur", "For export order", "Hold for testing"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Foundry Pattern")
    def generate_foundry_pattern(self, foundry=None, part_type=None, pattern_material=None, status=None, overrides=None):
        """Generates a pattern/tooling record with material, cavities, dimensions, life cycles and cost.

        Arguments:
        - ``foundry`` (default ``None``): Optional foundry value; the default or a generated value is used when omitted.
        - ``part_type`` (default ``None``): Optional part type override; a realistic value is chosen when omitted.
        - ``pattern_material`` (default ``None``): Optional pattern material value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``pattern_id``, ``pattern_code``, ``foundry_id``, ``foundry_name``, ``part_type``, ``pattern_material``, ``cavities``, ``dimensions_mm``, ``casting_weight_kg``, ``shrinkage_allowance_percent``, ``draft_angle_deg``, ``surface_finish``, ``life_cycles_design``, ``life_cycles_used``, ``remaining_cycles``, ``owner_type``, ``storage_location``, ``created_date``, ``cost``, ``verified``, ``foundry``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Foundry Pattern |
        """
        foundry = foundry or self.generate_foundry()
        part_type = part_type or random.choice(self.PART_TYPES)
        pattern_material = pattern_material or random.choice(["Aluminum", "Wood", "Resin", "Foam", "Steel", "3D Printed"])
        cavities = random.randint(1, 8)
        life = random.randint(500, 50000)
        cost = round(random.uniform(1200, 28000), 2)
        record = {
            "pattern_id": f"fnp_{secrets.token_hex(4)}",
            "pattern_code": f"PAT-{random.randint(1000, 9999)}",
            "foundry_id": foundry.get("foundry_id"),
            "foundry_name": foundry.get("name"),
            "part_type": part_type,
            "pattern_material": pattern_material,
            "cavities": cavities,
            "dimensions_mm": f"{random.randint(50, 900)} x {random.randint(50, 900)} x {random.randint(20, 500)}",
            "casting_weight_kg": round(random.uniform(0.3, 150.0), 2),
            "shrinkage_allowance_percent": round(random.uniform(0.8, 2.5), 2),
            "draft_angle_deg": round(random.uniform(0.5, 5.0), 1),
            "surface_finish": random.choice(["As cast", "Machined", "Polished", "Coated"]),
            "life_cycles_design": life,
            "life_cycles_used": random.randint(0, life),
            "remaining_cycles": max(0, life - random.randint(0, life)),
            "owner_type": random.choice(["Foundry owned", "Customer owned", "Tooling partner"]),
            "storage_location": random.choice(["Tool room A", "Tool room B", "Rack 3", "Pattern warehouse"]),
            "created_date": self._date_from_days(-random.randint(30, 1500)).isoformat(),
            "cost": cost,
            "verified": random.choice([True, True, False]),
            "foundry": foundry,
            "currency": foundry.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "stored", "maintenance", "retired"]),
            "notes": random.choice(["", "Customer tooling", "New pattern", "Needs coating", "High-volume use"]),
        }
        record["remaining_cycles"] = max(0, life - int(record["life_cycles_used"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Foundry Casting")
    def generate_foundry_casting(self, foundry=None, batch=None, pattern=None, process=None, quantity=None, status=None, overrides=None):
        """Generates a casting production record with quantity, weights, yield, defects, scrap and price.

        Arguments:
        - ``foundry`` (default ``None``): Optional foundry value; the default or a generated value is used when omitted.
        - ``batch`` (default ``None``): Optional material batch dictionary used to link fields.
        - ``pattern`` (default ``None``): Regular expression pattern.
        - ``process`` (default ``None``): Optional process value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``casting_id``, ``casting_code``, ``foundry_id``, ``foundry_name``, ``batch_id``, ``heat_number``, ``pattern_id``, ``pattern_code``, ``part_type``, ``alloy``, ``process``, ``quantity``, ``unit_weight_kg``, ``total_weight_kg``, ``yield_percent``, ``melt_weight_kg``, ``good_units``, ``defective_units``, ``scrap_percent``, ``unit_cost``, ``total_cost``, ``unit_price``, ``total_price``, ``finished_date``, ``heat_treated``, ``machined``, ``inspection_required``, ``foundry``, ``batch``, ``pattern``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Foundry Casting |
        """
        foundry = foundry or self.generate_foundry()
        batch = batch or self.generate_foundry_alloy_batch(foundry=foundry)
        pattern = pattern or self.generate_foundry_pattern(foundry=foundry)
        process = process or random.choice(foundry.get("processes", self.CASTING_PROCESSES))
        qty = int(quantity) if quantity is not None else random.randint(1, 500)
        unit_weight = float(pattern.get("casting_weight_kg", 2.0) or 2.0)
        total_weight = round(unit_weight * qty, 2)
        yield_pct = round(random.uniform(45, 82), 1)
        defective = random.randint(0, max(0, int(qty * 0.08)))
        good = qty - defective
        unit_cost = round((float(batch.get("cost_per_kg", 8.0)) * unit_weight / max(0.2, yield_pct / 100.0)) + random.uniform(1, 8), 2)
        price = round(unit_cost * random.uniform(1.45, 2.3), 2)
        record = {
            "casting_id": f"fnc_{secrets.token_hex(4)}",
            "casting_code": f"CAST-{self._now().date().strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "foundry_id": foundry.get("foundry_id"),
            "foundry_name": foundry.get("name"),
            "batch_id": batch.get("batch_id"),
            "heat_number": batch.get("heat_number"),
            "pattern_id": pattern.get("pattern_id"),
            "pattern_code": pattern.get("pattern_code"),
            "part_type": pattern.get("part_type"),
            "alloy": batch.get("alloy"),
            "process": process,
            "quantity": qty,
            "unit_weight_kg": unit_weight,
            "total_weight_kg": total_weight,
            "yield_percent": yield_pct,
            "melt_weight_kg": round(total_weight / max(0.2, yield_pct / 100.0), 2),
            "good_units": good,
            "defective_units": defective,
            "scrap_percent": round(defective / max(1, qty) * 100.0, 2),
            "unit_cost": unit_cost,
            "total_cost": round(unit_cost * qty, 2),
            "unit_price": price,
            "total_price": round(price * qty, 2),
            "finished_date": self._date_from_days(random.randint(0, 10)).isoformat(),
            "heat_treated": random.choice([True, True, False]) if foundry.get("heat_treatment") else False,
            "machined": random.choice([True, False]) if foundry.get("cnc_machining") else False,
            "inspection_required": True,
            "foundry": foundry,
            "batch": batch,
            "pattern": pattern,
            "currency": foundry.get("currency", "SAR"),
            "status": status or random.choice(["planned", "in_production", "in_production", "cleaning", "finished", "finished", "rejected"]),
            "notes": random.choice(["", "Tight tolerance", "Priority order", "High-volume run", "Sample castings"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Foundry Order")
    def generate_foundry_order(self, foundry=None, casting=None, quantity=None, status=None, overrides=None):
        """Generates a customer order with quantity, unit price, shipping, VAT and total.

        Arguments:
        - ``foundry`` (default ``None``): Optional foundry value; the default or a generated value is used when omitted.
        - ``casting`` (default ``None``): Optional casting value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``foundry_id``, ``foundry_name``, ``casting_id``, ``casting_code``, ``part_type``, ``alloy``, ``customer_name``, ``customer_contact``, ``quantity``, ``unit_price``, ``subtotal``, ``shipping_cost``, ``vat_amount``, ``total``, ``order_date``, ``delivery_date``, ``incoterm``, ``payment_terms``, ``requires_inspection``, ``requires_machining``, ``foundry``, ``casting``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Foundry Order |
        """
        foundry = foundry or self.generate_foundry()
        casting = casting or self.generate_foundry_casting(foundry=foundry)
        qty = int(quantity) if quantity is not None else random.randint(5, 1000)
        unit_price = float(casting.get("unit_price", 45.0))
        subtotal = round(unit_price * qty, 2)
        shipping = round(random.uniform(50, 1500), 2)
        vat = round((subtotal + shipping) * 0.15, 2)
        record = {
            "order_id": f"fno_{secrets.token_hex(4)}",
            "order_number": f"FO-{random.randint(100000, 999999)}",
            "foundry_id": foundry.get("foundry_id"),
            "foundry_name": foundry.get("name"),
            "casting_id": casting.get("casting_id"),
            "casting_code": casting.get("casting_code"),
            "part_type": casting.get("part_type"),
            "alloy": casting.get("alloy"),
            "customer_name": random.choice(["Gulf Machinery", "Saudi Pumps", "Desert Motors", "Red Sea Marine", "Power Systems Co", "Al Noor Engineering", "Global Equipment"]),
            "customer_contact": self._person(),
            "quantity": qty,
            "unit_price": unit_price,
            "subtotal": subtotal,
            "shipping_cost": shipping,
            "vat_amount": vat,
            "total": round(subtotal + shipping + vat, 2),
            "order_date": self._now().date().isoformat(),
            "delivery_date": self._date_from_days(random.randint(7, 45)).isoformat(),
            "incoterm": random.choice(["EXW", "FOB", "CIF", "DDP", "Local pickup"]),
            "payment_terms": random.choice(["Net 30", "Net 60", "50% deposit", "Cash on delivery", "Letter of Credit"]),
            "requires_inspection": random.choice([True, True, False]),
            "requires_machining": bool(casting.get("machined")),
            "foundry": foundry,
            "casting": casting,
            "currency": foundry.get("currency", "SAR"),
            "status": status or random.choice(["quoted", "confirmed", "in_production", "ready", "shipped", "delivered", "cancelled"]),
            "notes": random.choice(["", "Export crate required", "Mill certificate required", "Partial delivery allowed", "Rush order"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Foundry Inspection")
    def generate_foundry_inspection(self, foundry=None, casting=None, inspection_method=None, checked_units=None, status=None, overrides=None):
        """Generates a quality inspection with checked/passed/failed units, findings and result.

        Arguments:
        - ``foundry`` (default ``None``): Optional foundry value; the default or a generated value is used when omitted.
        - ``casting`` (default ``None``): Optional casting value; the default or a generated value is used when omitted.
        - ``inspection_method`` (default ``None``): Optional inspection method value; the default or a generated value is used when omitted.
        - ``checked_units`` (default ``None``): Optional checked units value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``foundry_id``, ``foundry_name``, ``casting_id``, ``casting_code``, ``part_type``, ``inspection_method``, ``date``, ``inspector_name``, ``checked_units``, ``passed_units``, ``failed_units``, ``pass_rate_percent``, ``defects``, ``dimensional_deviation_mm``, ``pressure_test_bar``, ``report_number``, ``certificate_issued``, ``foundry``, ``casting``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Foundry Inspection |
        """
        foundry = foundry or self.generate_foundry()
        casting = casting or self.generate_foundry_casting(foundry=foundry)
        inspection_method = inspection_method or random.choice(self.INSPECTION_METHODS)
        available = int(casting.get("good_units", 20) or 20)
        checked = int(checked_units) if checked_units is not None else max(1, min(available, random.randint(1, 50)))
        failed = random.randint(0, max(0, int(checked * 0.12)))
        passed = checked - failed
        result = "pass" if failed == 0 else ("conditional" if failed <= max(1, checked // 10) else "fail")
        record = {
            "inspection_id": f"fni_{secrets.token_hex(4)}",
            "inspection_code": f"QI-{self._now().date().strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "foundry_id": foundry.get("foundry_id"),
            "foundry_name": foundry.get("name"),
            "casting_id": casting.get("casting_id"),
            "casting_code": casting.get("casting_code"),
            "part_type": casting.get("part_type"),
            "inspection_method": inspection_method,
            "date": self._now().date().isoformat(),
            "inspector_name": self._person(),
            "checked_units": checked,
            "passed_units": passed,
            "failed_units": failed,
            "pass_rate_percent": round(passed / max(1, checked) * 100.0, 1),
            "defects": random.sample(["Porosity", "Shrinkage", "Cold shut", "Sand inclusion", "Crack", "Dimensional out of tolerance", "Surface finish"], k=min(failed, 4) if failed else 0),
            "dimensional_deviation_mm": round(random.uniform(0.0, 0.8), 2),
            "pressure_test_bar": random.randint(5, 50) if inspection_method == "Pressure Test" else None,
            "report_number": f"RPT-{random.randint(10000, 99999)}",
            "certificate_issued": result == "pass",
            "foundry": foundry,
            "casting": casting,
            "status": status or random.choice(["scheduled", "in_progress", "completed", "passed", "conditional", "failed"]),
            "notes": random.choice(["", "Customer witness present", "NDT report attached", "Rework required", "Approved for shipment"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Foundry Maintenance")
    def generate_foundry_maintenance(self, foundry=None, furnace=None, maintenance_type=None, start_date=None, status=None, overrides=None):
        """Generates furnace maintenance with downtime, labor, parts, total cost and next service date.

        Arguments:
        - ``foundry`` (default ``None``): Optional foundry value; the default or a generated value is used when omitted.
        - ``furnace`` (default ``None``): Optional furnace value; the default or a generated value is used when omitted.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``maintenance_code``, ``foundry_id``, ``foundry_name``, ``furnace_id``, ``furnace_code``, ``maintenance_type``, ``date``, ``technician_name``, ``downtime_hours``, ``labor_cost``, ``parts_cost``, ``total_cost``, ``parts_replaced``, ``production_lost_tons``, ``next_service_date``, ``furnace_available``, ``foundry``, ``furnace``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Foundry Maintenance |
        """
        foundry = foundry or self.generate_foundry()
        furnace = furnace or self.generate_foundry_furnace(foundry=foundry)
        maintenance_type = maintenance_type or random.choice(["Lining replacement", "Coil inspection", "Burner service", "Hydraulic check", "Refractory repair", "Sensor calibration", "Cooling system flush", "Annual overhaul"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        hours = random.randint(2, 48)
        labor = round(hours * random.uniform(80, 260), 2)
        parts = round(random.uniform(0, 18000), 2)
        record = {
            "maintenance_id": f"fnm_{secrets.token_hex(4)}",
            "maintenance_code": f"MNT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "foundry_id": foundry.get("foundry_id"),
            "foundry_name": foundry.get("name"),
            "furnace_id": furnace.get("furnace_id"),
            "furnace_code": furnace.get("furnace_code"),
            "maintenance_type": maintenance_type,
            "date": day.isoformat(),
            "technician_name": self._person(),
            "downtime_hours": hours,
            "labor_cost": labor,
            "parts_cost": parts,
            "total_cost": round(labor + parts, 2),
            "parts_replaced": random.sample(["Heating coil", "Refractory lining", "Burner nozzle", "Thermocouple", "Hydraulic valve", "Cooling fan", "Control relay"], k=random.randint(0, 4)),
            "production_lost_tons": round(hours * random.uniform(0.5, 4.0), 1),
            "next_service_date": (day + timedelta(days=random.choice([30, 60, 90, 180]))).isoformat(),
            "furnace_available": random.choice([True, True, False]),
            "foundry": foundry,
            "furnace": furnace,
            "currency": foundry.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "deferred", "on_hold"]),
            "notes": random.choice(["", "Spare parts ordered", "Rushed completion", "Test melt after service", "Vendor technician on site"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Foundry Certification")
    def generate_foundry_certification(self, foundry=None, certification_type=None, issue_date=None, status=None, overrides=None):
        """Generates a foundry certification/audit record with scope, score, dates and fee.

        Arguments:
        - ``foundry`` (default ``None``): Optional foundry value; the default or a generated value is used when omitted.
        - ``certification_type`` (default ``None``): Optional certification type override; a realistic value is chosen when omitted.
        - ``issue_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``certification_id``, ``certificate_number``, ``foundry_id``, ``foundry_name``, ``certification_type``, ``certifying_body``, ``auditor_name``, ``issue_date``, ``expiry_date``, ``duration_days``, ``audit_score``, ``major_findings``, ``minor_findings``, ``scope``, ``surveillance_audit_due``, ``certificate_fee``, ``vat_amount``, ``total``, ``foundry``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Foundry Certification |
        """
        foundry = foundry or self.generate_foundry()
        certification_type = certification_type or random.choice(["ISO 9001", "IATF 16949", "ISO 14001", "ISO 45001", "ASME", "API", "SASO", "Customer Audit"])
        day = date.fromisoformat(str(issue_date)) if issue_date else self._date_from_days(0)
        duration = random.choice([365, 730, 1095])
        score = random.randint(72, 100)
        fee = round(random.uniform(3000, 25000), 2)
        record = {
            "certification_id": f"fnz_{secrets.token_hex(4)}",
            "certificate_number": f"CERT-FND-{random.randint(100000, 999999)}",
            "foundry_id": foundry.get("foundry_id"),
            "foundry_name": foundry.get("name"),
            "certification_type": certification_type,
            "certifying_body": random.choice(["SGS", "Bureau Veritas", "TUV", "Intertek", "Lloyd's Register", "Saudi Standards"]),
            "auditor_name": self._person(),
            "issue_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "audit_score": score,
            "major_findings": random.randint(0, 2),
            "minor_findings": random.randint(0, 7),
            "scope": random.choice(["Design and manufacture of castings", "Production of iron castings", "Non-ferrous castings", "Machining and assembly", "Export manufacturing"]),
            "surveillance_audit_due": (day + timedelta(days=duration // 2)).isoformat(),
            "certificate_fee": fee,
            "vat_amount": round(fee * 0.15, 2),
            "total": round(fee * 1.15, 2),
            "foundry": foundry,
            "currency": foundry.get("currency", "SAR"),
            "status": status or random.choice(["planned", "in_progress", "approved", "approved", "expired", "suspended"]),
            "notes": random.choice(["", "Zero major findings", "Surveillance audit required", "Customer approved", "Certificate on file"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Foundry Invoice")
    def generate_foundry_invoice(self, foundry=None, order=None, maintenance=None, certification=None, machining_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled foundry invoice from orders, maintenance, certifications and machining fees.

        Arguments:
        - ``foundry`` (default ``None``): Optional foundry value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``maintenance`` (default ``None``): Optional maintenance value; the default or a generated value is used when omitted.
        - ``certification`` (default ``None``): Optional certification value; the default or a generated value is used when omitted.
        - ``machining_fee`` (default ``None``): Optional machining fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``foundry_id``, ``foundry_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_terms``, ``foundry``, ``order``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Foundry Invoice |
        """
        foundry = foundry or self.generate_foundry()
        items = []
        if order:
            items.append({"description": f"{order.get('part_type', 'Castings')} {order.get('alloy', '')} x {order.get('quantity', 0)}", "quantity": 1, "unit_price": float(order.get("subtotal", 0.0))})
            if float(order.get("shipping_cost", 0.0) or 0.0) > 0:
                items.append({"description": "Shipping", "quantity": 1, "unit_price": float(order.get("shipping_cost", 0.0))})
        if maintenance:
            items.append({"description": f"Furnace {maintenance.get('maintenance_type', 'maintenance')}", "quantity": 1, "unit_price": float(maintenance.get("total_cost", 0.0))})
        if certification:
            items.append({"description": f"{certification.get('certification_type', 'Certification')}", "quantity": 1, "unit_price": float(certification.get("certificate_fee", 0.0))})
        if machining_fee is not None:
            items.append({"description": "CNC machining service", "quantity": 1, "unit_price": float(machining_fee)})
        if not items:
            items.append({"description": "Custom casting production", "quantity": 1, "unit_price": round(float(foundry.get("annual_capacity_tons", 1000.0)) * 0.5, 2)})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"fni_{secrets.token_hex(4)}",
            "invoice_number": f"INV-FND-{random.randint(100000, 999999)}",
            "foundry_id": foundry.get("foundry_id"),
            "foundry_name": foundry.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": foundry.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=30)).isoformat(),
            "payment_terms": random.choice(["Net 15", "Net 30", "Net 60", "50% deposit", "On delivery"]),
            "foundry": foundry,
            "order": order,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Mill certificates attached", "Export order", "Customer account"]),
        }
        return self._merge_overrides(record, overrides)
