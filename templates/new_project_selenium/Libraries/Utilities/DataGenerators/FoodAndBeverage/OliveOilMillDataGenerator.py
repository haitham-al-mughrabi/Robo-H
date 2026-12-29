import random
import secrets
from datetime import date, datetime, timedelta, timezone
from datetime import date as date_type
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class OliveOilMillDataGenerator:
    """
    Robot Framework library for olive-oil mill test data: mills, groves,
    farmers, olive batches, pressing runs, oil lots, tastings, certifications,
    orders and invoices.

    Generators are dynamic, derive pressing yield and lot volume from parent
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${mill}= | Generate Olive Oil Mill | city=AlUla |
    | ${batch}= | Generate Olive Batch | variety=Nabali |
    | ${lot}= | Generate Olive Oil Lot | grade="Extra Virgin" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    OLIVE_VARIETIES = ["Nabali", "Souri", "Kalamata", "Arbequina", "Picual", "Mission", "Cornicabra", "Leccino", "Frantoio", "Koroneiki"]
    OIL_GRADES = ["Extra Virgin", "Virgin", "Ordinary Virgin", "Lampante", "Refined", "Pomace"]
    PRESS_METHODS = ["Cold Press", "Two-Phase Centrifugal", "Three-Phase Centrifugal", "Traditional Press", "Sinolea", "Cold Extraction"]
    CERTIFICATIONS = ["Organic", "PDO", "PGI", "ISO 22000", "HACCP", "Halal", "Lab Tested", "Single Origin"]
    CITIES = ["AlUla", "Al Jouf", "Tabuk", "Hail", "Riyadh", "Taif", "Abha", "Qassim", "Jazan"]
    DISTRICTS = ["Old Town", "Al Malqa", "Al Olaya", "Al Hamra", "Farm Road", "Valley Area", "North District", "South District"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    MILL_NAMES = ["Golden Grove Mill", "AlUla Olive Press", "Sahra Olive Mill", "Jouf Gold", "Desert Harvest", "Wadi Olive", "Sunrise Press", "Green Branch Mill"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(OliveOilMillDataGenerator.FIRST_NAMES)} {random.choice(OliveOilMillDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Olive Oil Mill Grades")
    def get_olive_oil_mill_grades(self):
        """Returns supported olive oil grades.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Olive Oil Mill Grades |
        """
        return list(self.OIL_GRADES)

    @keyword("Get Olive Oil Mill Press Methods")
    def get_olive_oil_mill_press_methods(self):
        """Returns supported olive pressing methods.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Olive Oil Mill Press Methods |
        """
        return list(self.PRESS_METHODS)

    @keyword("Generate Olive Oil Mill")
    def generate_olive_oil_mill(self, name=None, city=None, status=None, overrides=None):
        """Generates an olive-oil mill with capacity, press lines, storage, services and prices.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``mill_id``, ``mill_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``press_method``, ``press_lines``, ``daily_capacity_tons``, ``storage_tanks``, ``storage_capacity_liters``, ``oil_grades``, ``olive_varieties``, ``certifications``, ``organic_certified``, ``lab_on_site``, ``bottling_line``, ``bulk_sales``, ``tasting_room``, ``mill_shop``, ``pressing_fee_per_kg``, ``bottling_fee_per_liter``, ``bulk_oil_price_per_liter``, ``bottle_size_liters``, ``olive_buy_price_per_kg``, ``harvest_season``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Olive Oil Mill |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.MILL_NAMES)} {city}"
        lines = random.randint(1, 6)
        record = {
            "mill_id": f"oom_{secrets.token_hex(4)}",
            "mill_code": f"MILL-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Farm Road', 'Olive Road', 'King Fahd Road', 'Valley Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"press_{secrets.token_hex(3)}@olivemill.example.sa",
            "website": f"https://www.olivemill_{secrets.token_hex(2)}.example.sa",
            "press_method": random.choice(self.PRESS_METHODS),
            "press_lines": lines,
            "daily_capacity_tons": round(lines * random.uniform(8, 22), 1),
            "storage_tanks": random.randint(4, 30),
            "storage_capacity_liters": random.randint(10000, 180000),
            "oil_grades": random.sample(self.OIL_GRADES, k=random.randint(2, 4)),
            "olive_varieties": random.sample(self.OLIVE_VARIETIES, k=random.randint(3, 6)),
            "certifications": random.sample(self.CERTIFICATIONS, k=random.randint(1, 4)),
            "organic_certified": random.choice([True, True, False]),
            "lab_on_site": random.choice([True, True, False]),
            "bottling_line": random.choice([True, True, False]),
            "bulk_sales": random.choice([True, True, False]),
            "tasting_room": random.choice([True, False]),
            "mill_shop": random.choice([True, True, False]),
            "pressing_fee_per_kg": round(random.uniform(1.5, 5.5), 2),
            "bottling_fee_per_liter": round(random.uniform(2.0, 8.0), 2),
            "bulk_oil_price_per_liter": round(random.uniform(35, 95), 2),
            "bottle_size_liters": random.choice([0.25, 0.5, 0.75, 1.0, 5.0]),
            "olive_buy_price_per_kg": round(random.uniform(4.0, 12.0), 2),
            "harvest_season": random.choice(["Sep-Nov", "Oct-Dec", "Nov-Jan", "Year-round"]),
            "opening_hours": random.choice(["07:00-18:00", "08:00-17:00", "07:30-19:00", "09:00-16:00"]),
            "staff_count": random.randint(6, 60),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "harvest_season", "maintenance", "closed"]),
            "notes": random.choice(["", "Cold press specialist", "Farm tours available", "Organic harvest", "Bulk orders accepted"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Olive Farmer")
    def generate_olive_farmer(self, mill=None, name=None, variety=None, status=None, overrides=None):
        """Generates an olive farmer/grower profile linked to a mill.

        Arguments:
        - ``mill`` (default ``None``): Optional mill value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``variety`` (default ``None``): Optional olive variety override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``farmer_id``, ``farmer_code``, ``mill_id``, ``mill_name``, ``name``, ``phone``, ``email``, ``main_variety``, ``varieties``, ``farm_size_hectares``, ``tree_count``, ``average_tree_age``, ``irrigation_type``, ``organic``, ``annual_harvest_tons``, ``delivery_method``, ``contract_active``, ``mill``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Olive Farmer |
        """
        mill = mill or self.generate_olive_oil_mill()
        name = name or self._person()
        variety = variety or random.choice(mill.get("olive_varieties", self.OLIVE_VARIETIES))
        record = {
            "farmer_id": f"oof_{secrets.token_hex(4)}",
            "farmer_code": f"FRM-{random.randint(10000, 99999)}",
            "mill_id": mill.get("mill_id"),
            "mill_name": mill.get("name"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@olivefarm.example.sa",
            "main_variety": variety,
            "varieties": random.sample(self.OLIVE_VARIETIES, k=random.randint(1, 4)),
            "farm_size_hectares": round(random.uniform(1.5, 180.0), 1),
            "tree_count": random.randint(80, 12000),
            "average_tree_age": random.randint(5, 80),
            "irrigation_type": random.choice(["Drip", "Rainfed", "Sprinkler", "Well", "Mixed"]),
            "organic": random.choice([True, True, False]),
            "annual_harvest_tons": round(random.uniform(3, 220), 1),
            "delivery_method": random.choice(["Own transport", "Mill pickup", "Shared truck"]),
            "contract_active": random.choice([True, True, False]),
            "mill": mill,
            "status": status or random.choice(["active", "active", "active", "harvesting", "on_hold", "inactive"]),
            "notes": random.choice(["", "Family farm", "Organic grower", "Long-term supplier", "New grove"]),
        }
        record["annual_harvest_tons"] = round(record["farm_size_hectares"] * random.uniform(1.5, 5.0), 1)
        return self._merge_overrides(record, overrides)

    @keyword("Generate Olive Grove")
    def generate_olive_grove(self, mill=None, farmer=None, variety=None, status=None, overrides=None):
        """Generates an olive grove with area, trees, planting year, irrigation and yield.

        Arguments:
        - ``mill`` (default ``None``): Optional mill value; the default or a generated value is used when omitted.
        - ``farmer`` (default ``None``): Optional farmer value; the default or a generated value is used when omitted.
        - ``variety`` (default ``None``): Optional olive variety override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``grove_id``, ``grove_code``, ``mill_id``, ``farmer_id``, ``farmer_name``, ``name``, ``variety``, ``area_hectares``, ``tree_count``, ``planted_year``, ``tree_age``, ``irrigation_type``, ``soil_type``, ``organic``, ``average_yield_kg_per_tree``, ``estimated_harvest_tons``, ``last_pruning_date``, ``mill``, ``farmer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Olive Grove |
        """
        mill = mill or self.generate_olive_oil_mill()
        farmer = farmer or self.generate_olive_farmer(mill=mill)
        variety = variety or farmer.get("main_variety", random.choice(self.OLIVE_VARIETIES))
        planted = random.randint(1975, 2022)
        area = round(random.uniform(1.0, 60.0), 1)
        record = {
            "grove_id": f"oog_{secrets.token_hex(4)}",
            "grove_code": f"GRV-{random.randint(1000, 9999)}",
            "mill_id": mill.get("mill_id"),
            "farmer_id": farmer.get("farmer_id"),
            "farmer_name": farmer.get("name"),
            "name": random.choice(["North Grove", "Valley Grove", "Old Orchard", "Sunny Slope", "Water Well Grove", "Hill Grove"]),
            "variety": variety,
            "area_hectares": area,
            "tree_count": max(1, int(area * random.randint(120, 260))),
            "planted_year": planted,
            "tree_age": max(1, self._now().year - planted),
            "irrigation_type": random.choice(["Drip", "Rainfed", "Sprinkler", "Well", "Mixed"]),
            "soil_type": random.choice(["Sandy", "Loam", "Clay", "Limestone", "Rocky"]),
            "organic": random.choice([True, True, False]),
            "average_yield_kg_per_tree": random.randint(8, 55),
            "estimated_harvest_tons": round(max(1, int(area * 150)) * random.randint(8, 55) / 1000.0, 2),
            "last_pruning_date": self._date_from_days(-random.randint(30, 400)).isoformat(),
            "mill": mill,
            "farmer": farmer,
            "status": status or random.choice(["productive", "productive", "fruiting", "pruned", "recovering", "inactive"]),
            "notes": random.choice(["", "Irrigated by well", "Old trees", "High-yield variety", "Certified organic"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Olive Batch")
    def generate_olive_batch(self, mill=None, farmer=None, grove=None, variety=None, weight_kg=None, oil_yield_percent=None, status=None, overrides=None):
        """Generates an olive batch with weight, variety, yield and estimated oil volume.

        Arguments:
        - ``mill`` (default ``None``): Optional mill value; the default or a generated value is used when omitted.
        - ``farmer`` (default ``None``): Optional farmer value; the default or a generated value is used when omitted.
        - ``grove`` (default ``None``): Optional grove value; the default or a generated value is used when omitted.
        - ``variety`` (default ``None``): Optional olive variety override.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``oil_yield_percent`` (default ``None``): Optional oil yield percent value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_code``, ``mill_id``, ``mill_name``, ``farmer_id``, ``farmer_name``, ``grove_id``, ``variety``, ``harvest_date``, ``received_at``, ``weight_kg``, ``oil_yield_percent``, ``expected_oil_liters``, ``olive_condition``, ``ripeness``, ``origin``, ``temperature_c``, ``transport_method``, ``organic``, ``price_per_kg``, ``total_cost``, ``mill``, ``farmer``, ``grove``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Olive Batch |
        """
        mill = mill or self.generate_olive_oil_mill()
        farmer = farmer or self.generate_olive_farmer(mill=mill)
        grove = grove or self.generate_olive_grove(mill=mill, farmer=farmer)
        variety = variety or grove.get("variety", random.choice(self.OLIVE_VARIETIES))
        weight = round(float(weight_kg) if weight_kg is not None else random.uniform(250, 6000), 2)
        oil_yield_pct = round(float(oil_yield_percent) if oil_yield_percent is not None else random.uniform(12.0, 24.0), 1)
        expected_liters = round(weight * oil_yield_pct / 100.0, 2)
        received = self._now() - timedelta(hours=random.randint(1, 72))
        record = {
            "batch_id": f"oob_{secrets.token_hex(4)}",
            "batch_code": f"OLV-{received.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "mill_id": mill.get("mill_id"),
            "mill_name": mill.get("name"),
            "farmer_id": farmer.get("farmer_id"),
            "farmer_name": farmer.get("name"),
            "grove_id": grove.get("grove_id"),
            "variety": variety,
            "harvest_date": (received.date() - timedelta(days=random.randint(0, 5))).isoformat(),
            "received_at": self._iso(received),
            "weight_kg": weight,
            "oil_yield_percent": oil_yield_pct,
            "expected_oil_liters": expected_liters,
            "olive_condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Mixed"]),
            "ripeness": random.choice(["Green", "Turning", "Ripe", "Mixed"]),
            "origin": grove.get("name"),
            "temperature_c": random.randint(8, 28),
            "transport_method": random.choice(["Crates", "Bins", "Bags", "Trailer"]),
            "organic": bool(farmer.get("organic")),
            "price_per_kg": float(mill.get("olive_buy_price_per_kg", 8.0)),
            "total_cost": round(weight * float(mill.get("olive_buy_price_per_kg", 8.0)), 2),
            "mill": mill,
            "farmer": farmer,
            "grove": grove,
            "currency": mill.get("currency", "SAR"),
            "status": status or random.choice(["received", "received", "queued", "pressing", "pressed", "rejected"]),
            "notes": random.choice(["", "Fresh delivery", "Pressing priority", "Hand picked", "Small batch"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Olive Pressing Run")
    def generate_olive_pressing_run(self, mill=None, batch=None, press_method=None, start_date=None, hours=None, status=None, overrides=None):
        """Generates a pressing run with input weight, output oil liters, yield and temperature.

        Arguments:
        - ``mill`` (default ``None``): Optional mill value; the default or a generated value is used when omitted.
        - ``batch`` (default ``None``): Optional material batch dictionary used to link fields.
        - ``press_method`` (default ``None``): Optional press method value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``pressing_id``, ``pressing_code``, ``mill_id``, ``mill_name``, ``batch_id``, ``batch_code``, ``variety``, ``date``, ``start_time``, ``press_method``, ``input_kg``, ``oil_yield_percent``, ``output_liters``, ``pomace_kg``, ``wastewater_liters``, ``duration_hours``, ``mash_temp_c``, ``malaxation_minutes``, ``energy_kwh``, ``energy_cost``, ``labor_cost``, ``total_cost``, ``operator_name``, ``mill``, ``batch``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Olive Pressing Run |
        """
        mill = mill or self.generate_olive_oil_mill()
        batch = batch or self.generate_olive_batch(mill=mill)
        press_method = press_method or mill.get("press_method", random.choice(self.PRESS_METHODS))
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = float(hours) if hours is not None else round(random.uniform(1.5, 8.0), 1)
        input_kg = float(batch.get("weight_kg", 1000.0))
        yield_pct = float(batch.get("oil_yield_percent", 18.0))
        output_liters = round(input_kg * yield_pct / 100.0, 2)
        energy = round(duration * random.uniform(4, 18), 2)
        labor_rate = round(random.uniform(40, 100), 2)
        record = {
            "pressing_id": f"oop_{secrets.token_hex(4)}",
            "pressing_code": f"PRESS-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "mill_id": mill.get("mill_id"),
            "mill_name": mill.get("name"),
            "batch_id": batch.get("batch_id"),
            "batch_code": batch.get("batch_code"),
            "variety": batch.get("variety"),
            "date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "11:00", "14:00", "16:00"]),
            "press_method": press_method,
            "input_kg": input_kg,
            "oil_yield_percent": yield_pct,
            "output_liters": output_liters,
            "pomace_kg": round(input_kg * random.uniform(0.25, 0.55), 2),
            "wastewater_liters": round(input_kg * random.uniform(0.2, 0.8), 2),
            "duration_hours": duration,
            "mash_temp_c": random.randint(22, 32),
            "malaxation_minutes": random.choice([20, 30, 40, 45, 60]),
            "energy_kwh": energy,
            "energy_cost": round(energy * 0.25, 2),
            "labor_cost": round(duration * labor_rate, 2),
            "total_cost": round(energy * 0.25 + duration * labor_rate + float(mill.get("pressing_fee_per_kg", 2.0)) * input_kg, 2),
            "operator_name": self._person(),
            "mill": mill,
            "batch": batch,
            "currency": mill.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "paused"]),
            "notes": random.choice(["", "Cold extraction", "Good flow", "Small batch", "Filtered after rest"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Olive Oil Lot")
    def generate_olive_oil_lot(self, mill=None, pressing=None, grade=None, bottle_size_liters=None, status=None, overrides=None):
        """Generates an oil lot with grade, acidity, volume, bottles, price and inventory status.

        Arguments:
        - ``mill`` (default ``None``): Optional mill value; the default or a generated value is used when omitted.
        - ``pressing`` (default ``None``): Optional pressing value; the default or a generated value is used when omitted.
        - ``grade`` (default ``None``): Optional grade value; the default or a generated value is used when omitted.
        - ``bottle_size_liters`` (default ``None``): Optional bottle size liters value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``lot_id``, ``lot_code``, ``mill_id``, ``mill_name``, ``pressing_id``, ``batch_id``, ``variety``, ``grade``, ``production_date``, ``quantity_liters``, ``bottle_size_liters``, ``bottles_count``, ``acidity_percent``, ``peroxide_value``, ``polyphenols_mg_kg``, ``color``, ``filtration``, ``price_per_liter``, ``bottle_price``, ``total_value``, ``storage_tank``, ``certifications``, ``mill``, ``pressing``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Olive Oil Lot |
        """
        mill = mill or self.generate_olive_oil_mill()
        pressing = pressing or self.generate_olive_pressing_run(mill=mill)
        grade = grade or random.choice(self.OIL_GRADES)
        bottle_size = float(bottle_size_liters) if bottle_size_liters is not None else float(mill.get("bottle_size_liters", 0.5) or 0.5)
        liters = round(float(pressing.get("output_liters", 100.0)) * random.uniform(0.88, 0.98), 2)
        bottles = max(1, int(liters / max(0.01, bottle_size)))
        price_per_liter = round(float(mill.get("bulk_oil_price_per_liter", 55.0)) * {"Extra Virgin": 1.25, "Virgin": 1.05, "Ordinary Virgin": 0.9, "Lampante": 0.65, "Refined": 0.75, "Pomace": 0.5}.get(grade, 1.0), 2)
        acidity = round(random.uniform(0.1, 0.8), 2) if grade == "Extra Virgin" else round(random.uniform(0.8, 3.5), 2)
        record = {
            "lot_id": f"ool_{secrets.token_hex(4)}",
            "lot_code": f"LOT-{pressing.get('date', self._date_from_days(0).isoformat()).replace('-', '')}-{random.randint(100, 999)}",
            "mill_id": mill.get("mill_id"),
            "mill_name": mill.get("name"),
            "pressing_id": pressing.get("pressing_id"),
            "batch_id": pressing.get("batch_id"),
            "variety": pressing.get("variety"),
            "grade": grade,
            "production_date": pressing.get("date"),
            "quantity_liters": liters,
            "bottle_size_liters": bottle_size,
            "bottles_count": bottles,
            "acidity_percent": acidity,
            "peroxide_value": round(random.uniform(3.0, 18.0), 2),
            "polyphenols_mg_kg": random.randint(120, 850),
            "color": random.choice(["Golden green", "Green", "Yellow green", "Pale yellow", "Golden"]),
            "filtration": random.choice(["Filtered", "Unfiltered", "Decanted", "Naturally settled"]),
            "price_per_liter": price_per_liter,
            "bottle_price": round(price_per_liter * bottle_size, 2),
            "total_value": round(price_per_liter * liters, 2),
            "storage_tank": f"T-{random.randint(1, 30):02d}",
            "certifications": list(mill.get("certifications", [])),
            "mill": mill,
            "pressing": pressing,
            "currency": mill.get("currency", "SAR"),
            "status": status or random.choice(["stored", "stored", "bottled", "available", "reserved", "sold_out"]),
            "notes": random.choice(["", "Award candidate", "High polyphenols", "Single variety", "Limited edition"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Olive Oil Tasting")
    def generate_olive_oil_tasting(self, mill=None, lot=None, guests=None, date=None, status=None, overrides=None):
        """Generates an olive-oil tasting session with guests, fee, flavors and rating.

        Arguments:
        - ``mill`` (default ``None``): Optional mill value; the default or a generated value is used when omitted.
        - ``lot`` (default ``None``): Optional lot value; the default or a generated value is used when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``date`` (default ``None``): Optional date value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``tasting_id``, ``tasting_code``, ``mill_id``, ``mill_name``, ``lot_id``, ``lot_code``, ``date``, ``time``, ``duration_minutes``, ``guests``, ``host_name``, ``language``, ``includes_bread``, ``includes_mill_tour``, ``tasting_fee_per_guest``, ``total_fee``, ``flavor_notes``, ``rating``, ``mill``, ``lot``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Olive Oil Tasting |
        """
        mill = mill or self.generate_olive_oil_mill()
        lot = lot or self.generate_olive_oil_lot(mill=mill)
        guest_count = int(guests) if guests is not None else random.randint(1, 16)
        day = date_type.fromisoformat(str(date)) if date else self._date_from_days(None)
        fee = round(random.uniform(40, 140), 2)
        record = {
            "tasting_id": f"oot_{secrets.token_hex(4)}",
            "tasting_code": f"TAST-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "mill_id": mill.get("mill_id"),
            "mill_name": mill.get("name"),
            "lot_id": lot.get("lot_id"),
            "lot_code": lot.get("lot_code"),
            "date": day.isoformat(),
            "time": random.choice(["10:00", "11:30", "13:00", "15:00", "17:00"]),
            "duration_minutes": random.choice([30, 45, 60, 90]),
            "guests": guest_count,
            "host_name": self._person(),
            "language": random.choice(["Arabic", "English", "Bilingual"]),
            "includes_bread": random.choice([True, True, False]),
            "includes_mill_tour": random.choice([True, True, False]),
            "tasting_fee_per_guest": fee,
            "total_fee": round(fee * guest_count, 2),
            "flavor_notes": random.sample(["Fresh grass", "Green apple", "Almond", "Pepper", "Tomato leaf", "Artichoke", "Banana", "Butter", "Herbs"], k=random.randint(3, 5)),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "mill": mill,
            "lot": lot,
            "currency": mill.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "full", "completed", "cancelled"]),
            "notes": random.choice(["", "Group booking", "Private tasting", "Includes bottle", "Extra virgin focus"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Olive Oil Certification")
    def generate_olive_oil_certification(self, mill=None, lot=None, certification_type=None, issue_date=None, status=None, overrides=None):
        """Generates a certification record with lab results, validity and fee.

        Arguments:
        - ``mill`` (default ``None``): Optional mill value; the default or a generated value is used when omitted.
        - ``lot`` (default ``None``): Optional lot value; the default or a generated value is used when omitted.
        - ``certification_type`` (default ``None``): Optional certification type override; a realistic value is chosen when omitted.
        - ``issue_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``certification_id``, ``certificate_number``, ``mill_id``, ``mill_name``, ``lot_id``, ``lot_code``, ``certification_type``, ``issuing_body``, ``issue_date``, ``expiry_date``, ``duration_days``, ``lab_reference``, ``acidity_result``, ``peroxide_result``, ``passed``, ``certificate_fee``, ``vat_amount``, ``total``, ``lab_tests``, ``mill``, ``lot``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Olive Oil Certification |
        """
        mill = mill or self.generate_olive_oil_mill()
        lot = lot or self.generate_olive_oil_lot(mill=mill)
        certification_type = certification_type or random.choice(self.CERTIFICATIONS)
        day = date.fromisoformat(str(issue_date)) if issue_date else self._date_from_days(0)
        duration = random.choice([180, 365, 730])
        fee = round(random.uniform(500, 4500), 2)
        record = {
            "certification_id": f"ooc_{secrets.token_hex(4)}",
            "certificate_number": f"CERT-OLV-{random.randint(100000, 999999)}",
            "mill_id": mill.get("mill_id"),
            "mill_name": mill.get("name"),
            "lot_id": lot.get("lot_id"),
            "lot_code": lot.get("lot_code"),
            "certification_type": certification_type,
            "issuing_body": random.choice(["Saudi Food & Drug Authority", "Ministry of Environment", "Organic Authority", "International Olive Council", "SGS", "Bureau Veritas"]),
            "issue_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "lab_reference": f"LAB-{random.randint(10000, 99999)}",
            "acidity_result": float(lot.get("acidity_percent", 0.3)),
            "peroxide_result": float(lot.get("peroxide_value", 8.0)),
            "passed": random.choice([True, True, True, False]),
            "certificate_fee": fee,
            "vat_amount": round(fee * 0.15, 2),
            "total": round(fee * 1.15, 2),
            "lab_tests": random.sample(["Free fatty acids", "Peroxide value", "UV absorbance", "Moisture", "Pesticides", "Heavy metals", "Fatty acid profile"], k=random.randint(3, 6)),
            "mill": mill,
            "lot": lot,
            "currency": mill.get("currency", "SAR"),
            "status": status or random.choice(["submitted", "in_review", "approved", "approved", "expired", "rejected"]),
            "notes": random.choice(["", "Renewal due soon", "Export requirement", "Audit scheduled", "Certificate on file"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Olive Oil Order")
    def generate_olive_oil_order(self, mill=None, lot=None, quantity_liters=None, status=None, overrides=None):
        """Generates an olive-oil order with quantity, unit price, shipping, VAT and total.

        Arguments:
        - ``mill`` (default ``None``): Optional mill value; the default or a generated value is used when omitted.
        - ``lot`` (default ``None``): Optional lot value; the default or a generated value is used when omitted.
        - ``quantity_liters`` (default ``None``): Optional quantity liters value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``mill_id``, ``mill_name``, ``lot_id``, ``lot_code``, ``grade``, ``quantity_liters``, ``unit_price``, ``subtotal``, ``shipping_cost``, ``vat_amount``, ``total``, ``customer_name``, ``customer_type``, ``phone``, ``delivery_city``, ``delivery_method``, ``order_date``, ``delivery_date``, ``payment_method``, ``mill``, ``lot``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Olive Oil Order |
        """
        mill = mill or self.generate_olive_oil_mill()
        lot = lot or self.generate_olive_oil_lot(mill=mill)
        available = float(lot.get("quantity_liters", 200.0))
        qty = float(quantity_liters) if quantity_liters is not None else round(min(available, random.uniform(10, 200)), 1)
        qty = max(1.0, qty)
        price = float(lot.get("price_per_liter", 55.0))
        subtotal = round(price * qty, 2)
        shipping = round(random.uniform(30, 500), 2)
        vat = round((subtotal + shipping) * 0.15, 2)
        record = {
            "order_id": f"ooo_{secrets.token_hex(4)}",
            "order_number": f"OLO-{random.randint(100000, 999999)}",
            "mill_id": mill.get("mill_id"),
            "mill_name": mill.get("name"),
            "lot_id": lot.get("lot_id"),
            "lot_code": lot.get("lot_code"),
            "grade": lot.get("grade"),
            "quantity_liters": qty,
            "unit_price": price,
            "subtotal": subtotal,
            "shipping_cost": shipping,
            "vat_amount": vat,
            "total": round(subtotal + shipping + vat, 2),
            "customer_name": self._person(),
            "customer_type": random.choice(["Retail", "Restaurant", "Distributor", "Export", "Gift Shop", "Hotel"]),
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "delivery_city": random.choice(self.CITIES),
            "delivery_method": random.choice(["Courier", "Cold truck", "Mill pickup", "Freight"]),
            "order_date": self._date_from_days(0).isoformat(),
            "delivery_date": self._date_from_days(random.randint(1, 14)).isoformat(),
            "payment_method": random.choice(["Card", "Bank Transfer", "Cash", "Letter of Credit"]),
            "mill": mill,
            "lot": lot,
            "currency": mill.get("currency", "SAR"),
            "status": status or random.choice(["pending", "confirmed", "confirmed", "packed", "shipped", "delivered", "cancelled"]),
            "notes": random.choice(["", "Gift packaging", "Bulk bottles", "Export docs needed", "Sample attached"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Olive Oil Mill Invoice")
    def generate_olive_oil_mill_invoice(self, mill=None, order=None, tasting=None, certification=None, pressing_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled olive-mill invoice from orders, tastings, certifications and pressing fees.

        Arguments:
        - ``mill`` (default ``None``): Optional mill value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``tasting`` (default ``None``): Optional tasting value; the default or a generated value is used when omitted.
        - ``certification`` (default ``None``): Optional certification value; the default or a generated value is used when omitted.
        - ``pressing_fee`` (default ``None``): Optional pressing fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``mill_id``, ``mill_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``mill``, ``order``, ``tasting``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Olive Oil Mill Invoice |
        """
        mill = mill or self.generate_olive_oil_mill()
        items = []
        if order:
            items.append({"description": f"Olive oil {order.get('grade', '')} ({order.get('quantity_liters', 0)} L)", "quantity": 1, "unit_price": float(order.get("subtotal", 0.0))})
            if float(order.get("shipping_cost", 0.0) or 0.0) > 0:
                items.append({"description": "Shipping", "quantity": 1, "unit_price": float(order.get("shipping_cost", 0.0))})
        if tasting:
            items.append({"description": f"Tasting for {tasting.get('guests', 1)} guest(s)", "quantity": 1, "unit_price": float(tasting.get("total_fee", 0.0))})
        if certification:
            items.append({"description": f"{certification.get('certification_type', 'Certification')} fee", "quantity": 1, "unit_price": float(certification.get("certificate_fee", 0.0))})
        if pressing_fee is not None:
            items.append({"description": "Olive pressing service", "quantity": 1, "unit_price": float(pressing_fee)})
        if not items:
            items.append({"description": "Bulk olive oil", "quantity": 1, "unit_price": round(float(mill.get("bulk_oil_price_per_liter", 55.0)) * 10, 2)})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"ooi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-OLV-{random.randint(100000, 999999)}",
            "mill_id": mill.get("mill_id"),
            "mill_name": mill.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": mill.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Bank Transfer", "Cash", "Letter of Credit"]),
            "mill": mill,
            "order": order,
            "tasting": tasting,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Bulk sale", "Export documents attached", "Tasting included"]),
        }
        return self._merge_overrides(record, overrides)
