import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class HydroponicFarmDataGenerator:
    """
    Robot Framework library for hydroponic-farm test data: farms, growers,
    greenhouses, nutrient batches, crop cycles, harvests, orders, water tests,
    certifications and invoices.

    Generators are dynamic, derive yields, revenues and totals from crop cycles
    and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${farm}= | Generate Hydroponic Farm | city=Riyadh |
    | ${cycle}= | Generate Hydroponic Crop Cycle | crop=Lettuce |
    | ${harvest}= | Generate Hydroponic Harvest | cycle=${cycle} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SYSTEM_TYPES = ["Nutrient Film Technique", "Deep Water Culture", "Drip System", "Aeroponics", "Ebb and Flow", "Wick System", "Aquaponics", "Vertical Tower"]
    CROP_TYPES = ["Lettuce", "Basil", "Mint", "Strawberry", "Tomato", "Cucumber", "Pepper", "Spinach", "Kale", "Arugula", "Cherry Tomato", "Microgreens"]
    STANDARDS = ["Organic", "GlobalG.A.P.", "ISO 22000", "HACCP", "Saudi GAP", "Local Farm Certified"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Farm Zone", "Industrial City"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    FARM_NAMES = ["Green Future Farms", "Hydro Harvest", "Vertical Oasis", "Fresh Roots", "Desert Greens", "Smart Grow", "Al Noor Hydroponics", "Pure Leaf Farms"]
    BUYERS = ["City Fresh Market", "Gulf Hotels", "Healthy Bites", "Saudi Retail", "Fresh Direct", "Green Basket", "Elite Restaurants"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(HydroponicFarmDataGenerator.FIRST_NAMES)} {random.choice(HydroponicFarmDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Hydroponic System Types")
    def get_hydroponic_system_types(self):
        """Returns supported hydroponic growing system types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Hydroponic System Types |
        """
        return list(self.SYSTEM_TYPES)

    @keyword("Get Hydroponic Crop Types")
    def get_hydroponic_crop_types(self):
        """Returns supported hydroponic crop types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Hydroponic Crop Types |
        """
        return list(self.CROP_TYPES)

    @keyword("Generate Hydroponic Farm")
    def generate_hydroponic_farm(self, name=None, city=None, status=None, overrides=None):
        """Generates a hydroponic farm with greenhouses, systems, crops, water use, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``farm_id``, ``farm_code``, ``name``, ``owner_name``, ``farm_manager``, ``lead_agronomist``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``system_types``, ``greenhouses_count``, ``total_area_sqm``, ``crops``, ``monthly_output_kg``, ``water_source``, ``water_use_liters_per_kg``, ``recirculation_percent``, ``solar_powered``, ``climate_control``, ``automation_system``, ``lab_on_site``, ``packing_house``, ``cold_storage``, ``certifications``, ``organic_certified``, ``subscription_box_service``, ``farm_tours``, ``wholesale_price_per_kg``, ``retail_price_per_kg``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hydroponic Farm |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.FARM_NAMES)} {city}"
        greenhouses = random.randint(2, 30)
        record = {
            "farm_id": f"hdf_{secrets.token_hex(4)}",
            "farm_code": f"HDF-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "farm_manager": self._person(),
            "lead_agronomist": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Farm Road', 'Agri Zone Road', 'Highway Road', 'Green Valley Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"grow_{secrets.token_hex(3)}@hydroponicfarm.example.sa",
            "website": f"https://www.hydrofarm_{secrets.token_hex(2)}.example.sa",
            "system_types": random.sample(self.SYSTEM_TYPES, k=random.randint(2, 5)),
            "greenhouses_count": greenhouses,
            "total_area_sqm": greenhouses * random.randint(400, 2500),
            "crops": random.sample(self.CROP_TYPES, k=random.randint(4, 9)),
            "monthly_output_kg": random.randint(3000, 65000),
            "water_source": random.choice(["Well", "Municipal", "Treated water", "Rainwater", "Desalinated"]),
            "water_use_liters_per_kg": round(random.uniform(2, 15), 1),
            "recirculation_percent": random.randint(45, 95),
            "solar_powered": random.choice([True, True, False]),
            "climate_control": random.choice([True, True, False]),
            "automation_system": random.choice(["PLC", "IoT sensors", "Climate computer", "Manual", "Hybrid"]),
            "lab_on_site": random.choice([True, False]),
            "packing_house": random.choice([True, True, False]),
            "cold_storage": random.choice([True, False]),
            "certifications": random.sample(self.STANDARDS, k=random.randint(1, 3)),
            "organic_certified": random.choice([True, True, False]),
            "subscription_box_service": random.choice([True, False]),
            "farm_tours": random.choice([True, False]),
            "wholesale_price_per_kg": round(random.uniform(8, 35), 2),
            "retail_price_per_kg": round(random.uniform(18, 70), 2),
            "staff_count": random.randint(8, 160),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 900),
            "currency": "SAR",
            "status": status or random.choice(["operational", "operational", "operational", "harvesting", "maintenance", "expansion", "closed"]),
            "notes": random.choice(["", "Water-efficient production", "Farm tours available", "Supplying major retailers", "Year-round harvest"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hydroponic Grower")
    def generate_hydroponic_grower(self, farm=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a hydroponic grower profile with specialty, certifications, shift and experience.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``grower_id``, ``grower_code``, ``farm_id``, ``farm_name``, ``name``, ``email``, ``phone``, ``specialty``, ``crops_expertise``, ``certifications``, ``experience_years``, ``shift``, ``greenhouses_assigned``, ``languages``, ``harvests_supervised``, ``rating``, ``farm``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hydroponic Grower |
        """
        farm = farm or self.generate_hydroponic_farm()
        name = name or self._person()
        record = {
            "grower_id": f"hdg_{secrets.token_hex(4)}",
            "grower_code": f"GROW-{random.randint(10000, 99999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@grower.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Lettuce & Greens", "Tomatoes", "Strawberries", "Microgreens", "Nutrient Management", "Greenhouse Climate", "Vertical Farming", "Pest Control"]),
            "crops_expertise": random.sample(self.CROP_TYPES, k=random.randint(2, 5)),
            "certifications": random.sample(["Hydroponics Certificate", "Integrated Pest Management", "Food Safety", "Irrigation Technician", "Greenhouse Management", "First Aid"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25),
            "shift": random.choice(["Morning", "Evening", "Night", "Rotating", "Day"]),
            "greenhouses_assigned": random.randint(1, 8),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog", "Hindi"], k=random.randint(1, 3)),
            "harvests_supervised": random.randint(20, 3000),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "farm": farm,
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Nutrient specialist", "Greenhouse lead", "Bilingual", "IPM certified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hydroponic Greenhouse")
    def generate_hydroponic_greenhouse(self, farm=None, greenhouse_name=None, system_type=None, area_sqm=None, status=None, overrides=None):
        """Generates a greenhouse with area, system, plant capacity, climate controls and status.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``greenhouse_name`` (default ``None``): Optional greenhouse name override; a realistic value is chosen when omitted.
        - ``system_type`` (default ``None``): Optional solar system type override.
        - ``area_sqm`` (default ``None``): Optional area in square metres.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``greenhouse_id``, ``greenhouse_code``, ``farm_id``, ``farm_name``, ``name``, ``system_type``, ``area_sqm``, ``bays``, ``plant_capacity``, ``vertical_levels``, ``covering``, ``cooling_system``, ``heating``, ``humidity_control``, ``lighting``, ``sensor_count``, ``irrigation_automated``, ``co2_injection``, ``current_crops``, ``last_sanitized_date``, ``farm``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hydroponic Greenhouse |
        """
        farm = farm or self.generate_hydroponic_farm()
        system_type = system_type or random.choice(farm.get("system_types", self.SYSTEM_TYPES))
        area = float(area_sqm) if area_sqm is not None else round(random.uniform(300, 2500), 1)
        plants = max(50, int(area * random.uniform(2.0, 6.5)))
        record = {
            "greenhouse_id": f"hdgh_{secrets.token_hex(4)}",
            "greenhouse_code": f"GH-{random.randint(1, 99):02d}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "name": greenhouse_name or f"Greenhouse {random.randint(1, 30)}",
            "system_type": system_type,
            "area_sqm": area,
            "bays": random.randint(1, 8),
            "plant_capacity": plants,
            "vertical_levels": random.choice([1, 2, 3, 4, 5]),
            "covering": random.choice(["Glass", "Polycarbonate", "Polyethylene", "Shade net"]),
            "cooling_system": random.choice(["Evaporative pads", "Fans", "HVAC", "Mist", "Shade"]),
            "heating": random.choice([False, False, True]),
            "humidity_control": random.choice([True, True, False]),
            "lighting": random.choice(["Natural", "LED supplemental", "Grow lights", "Hybrid"]),
            "sensor_count": random.randint(4, 80),
            "irrigation_automated": True,
            "co2_injection": random.choice([True, False]),
            "current_crops": random.sample(farm.get("crops", self.CROP_TYPES), k=min(len(farm.get("crops", self.CROP_TYPES)), random.randint(1, 4))),
            "last_sanitized_date": self._date_from_days(-random.randint(1, 60)).isoformat(),
            "farm": farm,
            "status": status or random.choice(["active", "active", "active", "planting", "harvesting", "sanitizing", "maintenance", "idle"]),
            "notes": random.choice(["", "Climate controlled", "New LED lights", "Vertical racks", "High-yield house"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hydroponic Nutrient Batch")
    def generate_hydroponic_nutrient_batch(self, farm=None, greenhouse=None, recipe_name=None, volume_liters=None, status=None, overrides=None):
        """Generates a nutrient solution batch with recipe, volume, pH, EC, nutrients and cost.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``greenhouse`` (default ``None``): Optional greenhouse record to link or reuse.
        - ``recipe_name`` (default ``None``): Optional recipe name override; a realistic value is chosen when omitted.
        - ``volume_liters`` (default ``None``): Optional pool volume in litres; computed from dimensions when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_code``, ``farm_id``, ``greenhouse_id``, ``greenhouse_name``, ``recipe_name``, ``volume_liters``, ``ph``, ``ec_ms_cm``, ``water_temperature_c``, ``nutrients``, ``calcium_ppm``, ``nitrogen_ppm``, ``potassium_ppm``, ``phosphorus_ppm``, ``cost_per_liter``, ``total_cost``, ``prepared_by``, ``prepared_at``, ``lab_verified``, ``farm``, ``greenhouse``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hydroponic Nutrient Batch |
        """
        farm = farm or self.generate_hydroponic_farm()
        greenhouse = greenhouse or self.generate_hydroponic_greenhouse(farm=farm)
        recipe_name = recipe_name or random.choice(["Lettuce A/B", "Tomato Grow", "Strawberry Bloom", "Herb Mix", "Microgreen Light", "Cucumber High-K", "Seedling Starter"])
        volume = float(volume_liters) if volume_liters is not None else random.choice([200, 500, 1000, 2000, 5000])
        cost_per_liter = round(random.uniform(0.15, 0.9), 3)
        record = {
            "batch_id": f"hdnb_{secrets.token_hex(4)}",
            "batch_code": f"NUT-{random.randint(100000, 999999)}",
            "farm_id": farm.get("farm_id"),
            "greenhouse_id": greenhouse.get("greenhouse_id"),
            "greenhouse_name": greenhouse.get("name"),
            "recipe_name": recipe_name,
            "volume_liters": volume,
            "ph": round(random.uniform(5.5, 6.5), 2),
            "ec_ms_cm": round(random.uniform(1.2, 3.2), 2),
            "water_temperature_c": round(random.uniform(18, 26), 1),
            "nutrients": random.sample(["Calcium Nitrate", "Potassium Nitrate", "Magnesium Sulfate", "Mono Potassium Phosphate", "Iron Chelate", "Trace Mix A", "Trace Mix B", "Potassium Sulfate"], k=random.randint(4, 7)),
            "calcium_ppm": random.randint(100, 220),
            "nitrogen_ppm": random.randint(120, 260),
            "potassium_ppm": random.randint(150, 340),
            "phosphorus_ppm": random.randint(30, 80),
            "cost_per_liter": cost_per_liter,
            "total_cost": round(volume * cost_per_liter, 2),
            "prepared_by": self._person(),
            "prepared_at": self._iso(self._now() - timedelta(hours=random.randint(1, 48))),
            "lab_verified": random.choice([True, True, False]),
            "farm": farm,
            "greenhouse": greenhouse,
            "currency": farm.get("currency", "SAR"),
            "status": status or random.choice(["prepared", "prepared", "in_use", "stored", "testing", "discarded"]),
            "notes": random.choice(["", "EC adjusted", "New recipe", "Lab checked", "For leafy greens"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hydroponic Crop Cycle")
    def generate_hydroponic_crop_cycle(self, farm=None, greenhouse=None, crop=None, planted_date=None, harvest_days=None, plants_count=None, status=None, overrides=None):
        """Generates a crop cycle with planting date, harvest schedule, plant count and expected yield.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``greenhouse`` (default ``None``): Optional greenhouse record to link or reuse.
        - ``crop`` (default ``None``): Optional crop type override.
        - ``planted_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``harvest_days`` (default ``None``): Optional day offset/value for harvest days; derived from today when omitted.
        - ``plants_count`` (default ``None``): Optional number of plants items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``cycle_id``, ``cycle_code``, ``farm_id``, ``farm_name``, ``greenhouse_id``, ``greenhouse_name``, ``crop``, ``variety``, ``planted_date``, ``harvest_days``, ``expected_harvest_date``, ``plants_count``, ``growing_area_sqm``, ``seedling_source``, ``nutrient_recipe``, ``grower_name``, ``expected_yield_kg``, ``expected_yield_per_plant_kg``, ``projected_revenue``, ``pests_detected``, ``farm``, ``greenhouse``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hydroponic Crop Cycle |
        """
        farm = farm or self.generate_hydroponic_farm()
        greenhouse = greenhouse or self.generate_hydroponic_greenhouse(farm=farm)
        crop = crop or random.choice(farm.get("crops", self.CROP_TYPES))
        day = date.fromisoformat(str(planted_date)) if planted_date else self._date_from_days(-random.randint(5, 40))
        cycle_days = int(harvest_days) if harvest_days is not None else {"Lettuce": 35, "Basil": 28, "Mint": 30, "Strawberry": 70, "Tomato": 90, "Cucumber": 60, "Pepper": 80, "Spinach": 32, "Kale": 40, "Arugula": 25, "Cherry Tomato": 85, "Microgreens": 12}.get(crop, 45)
        plants = int(plants_count) if plants_count is not None else random.randint(200, 12000)
        yield_per_plant = {"Lettuce": 0.35, "Basil": 0.12, "Mint": 0.1, "Strawberry": 0.4, "Tomato": 4.5, "Cucumber": 3.2, "Pepper": 1.5, "Spinach": 0.25, "Kale": 0.4, "Arugula": 0.18, "Cherry Tomato": 3.0, "Microgreens": 0.03}.get(crop, 0.5)
        expected = round(plants * yield_per_plant * random.uniform(0.85, 1.15), 2)
        record = {
            "cycle_id": f"hdc_{secrets.token_hex(4)}",
            "cycle_code": f"CYC-{crop[:3].upper()}-{random.randint(1000, 9999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "greenhouse_id": greenhouse.get("greenhouse_id"),
            "greenhouse_name": greenhouse.get("name"),
            "crop": crop,
            "variety": random.choice(["Green", "Red", "Romaine", "Butterhead", "Local", "Hybrid", "Heirloom"]),
            "planted_date": day.isoformat(),
            "harvest_days": cycle_days,
            "expected_harvest_date": (day + timedelta(days=cycle_days)).isoformat(),
            "plants_count": plants,
            "growing_area_sqm": round(plants / random.uniform(8, 25), 1),
            "seedling_source": random.choice(["On-site nursery", "Local supplier", "Imported seed", "Lab culture"]),
            "nutrient_recipe": random.choice(["Lettuce A/B", "Tomato Grow", "Strawberry Bloom", "Herb Mix", "Microgreen Light"]),
            "grower_name": self._person(),
            "expected_yield_kg": expected,
            "expected_yield_per_plant_kg": round(expected / max(1, plants), 3),
            "projected_revenue": round(expected * float(farm.get("wholesale_price_per_kg", 15.0)), 2),
            "pests_detected": random.choice([False, False, False, True]),
            "farm": farm,
            "greenhouse": greenhouse,
            "currency": farm.get("currency", "SAR"),
            "status": status or random.choice(["planned", "planted", "growing", "growing", "flowering", "harvest_ready", "harvested", "failed"]),
            "notes": random.choice(["", "Uniform germination", "High-density rack", "Target premium market", "Monitor EC"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hydroponic Harvest")
    def generate_hydroponic_harvest(self, farm=None, cycle=None, harvest_date=None, quantity_kg=None, status=None, overrides=None):
        """Generates a harvest record with quantity, grade, price, revenue and waste.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``cycle`` (default ``None``): Optional crop-cycle record to link or reuse.
        - ``harvest_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``quantity_kg`` (default ``None``): Optional quantity kg value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``harvest_id``, ``harvest_code``, ``farm_id``, ``farm_name``, ``cycle_id``, ``cycle_code``, ``greenhouse_id``, ``crop``, ``date``, ``quantity_kg``, ``expected_quantity_kg``, ``yield_variance_percent``, ``grade``, ``units_packed``, ``waste_kg``, ``harvest_hours``, ``workers``, ``packed``, ``cold_stored``, ``price_per_kg``, ``revenue``, ``farm``, ``cycle``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hydroponic Harvest |
        """
        farm = farm or self.generate_hydroponic_farm()
        cycle = cycle or self.generate_hydroponic_crop_cycle(farm=farm)
        day = date.fromisoformat(str(harvest_date)) if harvest_date else self._date_from_days(0)
        expected = float(cycle.get("expected_yield_kg", 500.0) or 500.0)
        qty = round(float(quantity_kg) if quantity_kg is not None else expected * random.uniform(0.8, 1.12), 2)
        price = float(farm.get("wholesale_price_per_kg", 15.0))
        record = {
            "harvest_id": f"hdr_{secrets.token_hex(4)}",
            "harvest_code": f"HARV-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "cycle_id": cycle.get("cycle_id"),
            "cycle_code": cycle.get("cycle_code"),
            "greenhouse_id": cycle.get("greenhouse_id"),
            "crop": cycle.get("crop"),
            "date": day.isoformat(),
            "quantity_kg": qty,
            "expected_quantity_kg": expected,
            "yield_variance_percent": round((qty - expected) / max(0.01, expected) * 100.0, 1),
            "grade": random.choice(["A", "A", "A", "B", "B", "C"]),
            "units_packed": max(1, int(qty / random.choice([0.25, 0.5, 1.0]))),
            "waste_kg": round(qty * random.uniform(0.01, 0.06), 2),
            "harvest_hours": round(random.uniform(2.0, 12.0), 1),
            "workers": random.randint(2, 20),
            "packed": random.choice([True, True, True, False]),
            "cold_stored": random.choice([True, True, False]),
            "price_per_kg": price,
            "revenue": round(qty * price, 2),
            "farm": farm,
            "cycle": cycle,
            "currency": farm.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "harvested", "harvested", "packed", "shipped", "rejected"]),
            "notes": random.choice(["", "Premium quality", "Fresh morning harvest", "Packed for retail", "Short shelf life"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hydroponic Order")
    def generate_hydroponic_order(self, farm=None, harvest=None, quantity_kg=None, status=None, overrides=None):
        """Generates a customer order with quantity, unit price, shipping, VAT and total.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``harvest`` (default ``None``): Optional harvest record to link or reuse.
        - ``quantity_kg`` (default ``None``): Optional quantity kg value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``farm_id``, ``farm_name``, ``harvest_id``, ``crop``, ``quantity_kg``, ``unit_price``, ``subtotal``, ``shipping_cost``, ``vat_amount``, ``total``, ``buyer_name``, ``buyer_type``, ``delivery_city``, ``delivery_date``, ``cold_chain``, ``packaging``, ``payment_method``, ``farm``, ``harvest``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hydroponic Order |
        """
        farm = farm or self.generate_hydroponic_farm()
        harvest = harvest or self.generate_hydroponic_harvest(farm=farm)
        available = float(harvest.get("quantity_kg", 100.0) or 100.0)
        qty = round(float(quantity_kg) if quantity_kg is not None else min(available, random.uniform(5, 150)), 2)
        qty = max(0.5, qty)
        price = float(harvest.get("price_per_kg", farm.get("wholesale_price_per_kg", 15.0)))
        subtotal = round(price * qty, 2)
        shipping = round(random.uniform(20, 350), 2)
        vat = round((subtotal + shipping) * 0.15, 2)
        record = {
            "order_id": f"hdo_{secrets.token_hex(4)}",
            "order_number": f"HDO-{random.randint(100000, 999999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "harvest_id": harvest.get("harvest_id"),
            "crop": harvest.get("crop"),
            "quantity_kg": qty,
            "unit_price": price,
            "subtotal": subtotal,
            "shipping_cost": shipping,
            "vat_amount": vat,
            "total": round(subtotal + shipping + vat, 2),
            "buyer_name": random.choice(self.BUYERS),
            "buyer_type": random.choice(["Supermarket", "Restaurant", "Hotel", "Distributor", "Subscription", "Institution"]),
            "delivery_city": random.choice(self.CITIES),
            "delivery_date": self._date_from_days(random.randint(1, 5)).isoformat(),
            "cold_chain": random.choice([True, True, False]),
            "packaging": random.choice(["Clamshell", "Crate", "Bag", "Box", "Reusable crate"]),
            "payment_method": random.choice(["Card", "Bank Transfer", "Cash", "Credit Terms"]),
            "farm": farm,
            "harvest": harvest,
            "currency": farm.get("currency", "SAR"),
            "status": status or random.choice(["pending", "confirmed", "confirmed", "packed", "shipped", "delivered", "cancelled"]),
            "notes": random.choice(["", "Early morning delivery", "Organic label required", "Weekly standing order", "Cold truck needed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hydroponic Water Test")
    def generate_hydroponic_water_test(self, farm=None, greenhouse=None, test_date=None, ph=None, ec=None, status=None, overrides=None):
        """Generates a water quality test with pH, EC, temperature, dissolved oxygen and result.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``greenhouse`` (default ``None``): Optional greenhouse record to link or reuse.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``ph`` (default ``None``): Optional ph value; the default or a generated value is used when omitted.
        - ``ec`` (default ``None``): Optional ec value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``farm_id``, ``greenhouse_id``, ``greenhouse_name``, ``date``, ``sampled_by``, ``water_source``, ``ph``, ``ec_ms_cm``, ``water_temperature_c``, ``dissolved_oxygen_mg_l``, ``turbidity_ntu``, ``chlorine_ppm``, ``sodium_ppm``, ``calcium_ppm``, ``microbial_count_cfu``, ``passed``, ``result``, ``recommendation``, ``next_test_date``, ``farm``, ``greenhouse``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hydroponic Water Test |
        """
        farm = farm or self.generate_hydroponic_farm()
        greenhouse = greenhouse or self.generate_hydroponic_greenhouse(farm=farm)
        day = date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0)
        ph_value = round(float(ph) if ph is not None else random.uniform(5.2, 7.0), 2)
        ec_value = round(float(ec) if ec is not None else random.uniform(1.0, 3.6), 2)
        do_value = round(random.uniform(5.5, 9.0), 1)
        passed = 5.5 <= ph_value <= 6.5 and 1.2 <= ec_value <= 3.2 and do_value >= 5.5
        record = {
            "test_id": f"hdw_{secrets.token_hex(4)}",
            "test_code": f"WT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "farm_id": farm.get("farm_id"),
            "greenhouse_id": greenhouse.get("greenhouse_id"),
            "greenhouse_name": greenhouse.get("name"),
            "date": day.isoformat(),
            "sampled_by": self._person(),
            "water_source": farm.get("water_source"),
            "ph": ph_value,
            "ec_ms_cm": ec_value,
            "water_temperature_c": round(random.uniform(17, 27), 1),
            "dissolved_oxygen_mg_l": do_value,
            "turbidity_ntu": round(random.uniform(0.2, 6.0), 2),
            "chlorine_ppm": round(random.uniform(0.0, 1.2), 2),
            "sodium_ppm": random.randint(10, 160),
            "calcium_ppm": random.randint(80, 240),
            "microbial_count_cfu": random.randint(0, 900),
            "passed": passed,
            "result": "pass" if passed else "adjust_required",
            "recommendation": "No action" if passed else random.choice(["Adjust pH", "Dilute nutrients", "Increase aeration", "Change water"]),
            "next_test_date": (day + timedelta(days=random.choice([3, 7, 14, 30]))).isoformat(),
            "farm": farm,
            "greenhouse": greenhouse,
            "status": status or random.choice(["scheduled", "completed", "completed", "passed", "failed", "archived"]),
            "notes": random.choice(["", "Lab sample sent", "Sensor verified", "Within range", "Adjustment applied"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hydroponic Certification")
    def generate_hydroponic_certification(self, farm=None, standard=None, issue_date=None, status=None, overrides=None):
        """Generates a farm certification with standard, audit score, validity dates and fee.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``standard`` (default ``None``): Optional certification standard override.
        - ``issue_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``certification_id``, ``certificate_number``, ``farm_id``, ``farm_name``, ``standard``, ``certifying_body``, ``issue_date``, ``expiry_date``, ``duration_days``, ``audit_score``, ``major_findings``, ``minor_findings``, ``water_test_passed``, ``residue_test_passed``, ``auditor_name``, ``scope``, ``certificate_fee``, ``vat_amount``, ``total``, ``farm``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hydroponic Certification |
        """
        farm = farm or self.generate_hydroponic_farm()
        standard = standard or random.choice(self.STANDARDS)
        day = date.fromisoformat(str(issue_date)) if issue_date else self._date_from_days(0)
        duration = random.choice([365, 730])
        score = random.randint(78, 100)
        fee = round(random.uniform(2500, 18000), 2)
        record = {
            "certification_id": f"hdcert_{secrets.token_hex(4)}",
            "certificate_number": f"CERT-HDF-{random.randint(100000, 999999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "standard": standard,
            "certifying_body": random.choice(["Saudi GAP", "SGS", "Bureau Veritas", "Ministry of Environment", "Organic Authority", "GlobalG.A.P. Body"]),
            "issue_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "audit_score": score,
            "major_findings": random.randint(0, 2),
            "minor_findings": random.randint(0, 6),
            "water_test_passed": random.choice([True, True, False]),
            "residue_test_passed": random.choice([True, True, False]),
            "auditor_name": self._person(),
            "scope": random.choice(["Hydroponic vegetable production", "Leafy greens", "Greenhouse production", "Pesticide-free produce", "Organic hydroponics"]),
            "certificate_fee": fee,
            "vat_amount": round(fee * 0.15, 2),
            "total": round(fee * 1.15, 2),
            "farm": farm,
            "currency": farm.get("currency", "SAR"),
            "status": status or random.choice(["applied", "in_review", "approved", "approved", "active", "expired", "suspended"]),
            "notes": random.choice(["", "Annual renewal due", "Export compliant", "Zero major findings", "Certificate on file"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Hydroponic Farm Invoice")
    def generate_hydroponic_farm_invoice(self, farm=None, order=None, certification=None, water_test_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled hydroponic-farm invoice from orders, certifications and lab fees.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``certification`` (default ``None``): Optional certification value; the default or a generated value is used when omitted.
        - ``water_test_fee`` (default ``None``): Optional water test fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``farm_id``, ``farm_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``farm``, ``order``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hydroponic Farm Invoice |
        """
        farm = farm or self.generate_hydroponic_farm()
        items = []
        if order:
            items.append({"description": f"{order.get('crop', 'Produce')} x {order.get('quantity_kg', 0)} kg", "quantity": 1, "unit_price": float(order.get("subtotal", 0.0))})
            if float(order.get("shipping_cost", 0.0) or 0.0) > 0:
                items.append({"description": "Cold-chain shipping", "quantity": 1, "unit_price": float(order.get("shipping_cost", 0.0))})
        if certification:
            items.append({"description": f"{certification.get('standard', 'Certification')} certificate", "quantity": 1, "unit_price": float(certification.get("certificate_fee", 0.0))})
        if water_test_fee is not None:
            items.append({"description": "Water quality lab test", "quantity": 1, "unit_price": float(water_test_fee)})
        if not items:
            items.append({"description": "Fresh hydroponic produce", "quantity": 1, "unit_price": round(float(farm.get("wholesale_price_per_kg", 15.0)) * 20, 2)})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"hdi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-HDF-{random.randint(100000, 999999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": farm.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Bank Transfer", "Cash", "Credit Terms"]),
            "farm": farm,
            "order": order,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Weekly standing order", "Certification included", "Fresh produce delivery"]),
        }
        return self._merge_overrides(record, overrides)
