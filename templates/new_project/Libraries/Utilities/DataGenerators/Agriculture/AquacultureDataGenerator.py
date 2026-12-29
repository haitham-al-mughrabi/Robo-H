import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AquacultureDataGenerator:
    """
    Robot Framework library for aquaculture/fish-farm test data: farms, ponds,
    stocking batches, feeding records, water quality tests, harvests and
    mortality records.

    Examples:
    | ${farm}= | Generate Fish Farm | species="Tilapia" |
    | ${pond}= | Generate Aquaculture Pond | farm=${farm} |
    | ${harvest}= | Generate Aquaculture Harvest | pond=${pond} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SPECIES = ["Tilapia", "Sea Bass", "Sea Bream", "Shrimp", "Salmon", "Catfish", "Carp", "Grouper", "Snapper", "Trout", "Mussels", "Oysters"]
    SYSTEM_TYPES = ["Pond", "Raceway", "Recirculating Aquaculture System (RAS)", "Cage", "Tank", "Hatchery", "Integrated Multi-Trophic", "Biofloc"]
    WATER_SOURCES = ["Sea water", "Brackish well", "Freshwater well", "River", "Spring", "Municipal treated", "Recycled RAS"]
    FEED_BRANDS = ["AquaGrow", "Skretting", "BioMar", "Aller Aqua", "Local Feed Co.", "Tilapia Pro"]
    FEED_SIZES = ["0.5mm", "1mm", "2mm", "3mm", "4mm", "6mm", "8mm", "10mm"]
    HEALTH_STATUSES = ["healthy", "healthy", "healthy", "stressed", "disease_suspected", "treated", "mortality_event"]
    DISEASES = ["None", "None", "None", "Fin rot", "Ich", "Streptococcus", "Vibrio", "Gill disease", "Parasites", "Saprolegnia"]
    HARVEST_GRADES = ["A", "A", "B", "C", "Premium", "Processing"]
    CITIES = ["Jeddah", "Dammam", "Al Lith", "Yanbu", "Jazan", "Riyadh", "Tabuk", "NEOM", "Al Ahsa"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(AquacultureDataGenerator.FIRST_NAMES)} {random.choice(AquacultureDataGenerator.LAST_NAMES)}"

    @keyword("Get Aquaculture Species")
    def get_aquaculture_species(self):
        """Returns supported aquaculture species.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Aquaculture Species |
        """
        return list(self.SPECIES)

    @keyword("Get Aquaculture System Types")
    def get_aquaculture_system_types(self):
        """Returns supported aquaculture production systems.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Aquaculture System Types |
        """
        return list(self.SYSTEM_TYPES)

    @keyword("Generate Fish Farm")
    def generate_fish_farm(self, name=None, species=None, system_type=None, city=None, status=None):
        """Generates a fish farm with species, system, area, license and production capacity.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``species`` (default ``None``): Optional fish species override.
        - ``system_type`` (default ``None``): Optional solar system type override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``farm_id``, ``farm_code``, ``name``, ``owner_name``, ``owner_phone``, ``city``, ``region``, ``address``, ``latitude``, ``longitude``, ``system_type``, ``main_species``, ``secondary_species``, ``water_source``, ``total_area_hectares``, ``ponds_count``, ``total_water_volume_m3``, ``annual_capacity_tons``, ``current_stock_kg``, ``license_number``, ``license_expiry``, ``environmental_permit``, ``water_recirculation_percent``, ``solar_powered``, ``employees_count``, ``hatchery_onsite``, ``processing_plant``, ``certifications``, ``established_year``, ``status``.

        Example:
        | ${result}= | Generate Fish Farm |
        """
        species = species or random.choice(self.SPECIES)
        if species not in self.SPECIES:
            raise ValueError(f"Unsupported species '{species}'")
        system_type = system_type or random.choice(self.SYSTEM_TYPES)
        if system_type not in self.SYSTEM_TYPES:
            system_type = random.choice(self.SYSTEM_TYPES)
        city = city or random.choice(self.CITIES)
        ponds = random.randint(2, 60)
        capacity_tons = round(random.uniform(5, 1500), 1)
        return {
            "farm_id": f"aqf_{secrets.token_hex(4)}",
            "farm_code": f"AF-{city[:3].upper()}-{random.randint(100, 999)}",
            "name": name or f"{city} {random.choice(['Blue', 'Gulf', 'Red Sea', 'Oasis', 'Desert', 'Coastal'])} Aquaculture Farm",
            "owner_name": self._person(),
            "owner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "region": random.choice(["Makkah", "Eastern Province", "Tabuk", "Jazan", "Madinah", "Riyadh", "Asir"]),
            "address": f"{city} - {random.choice(['Coastal Road', 'Industrial Area', 'Agricultural Zone', 'Port Road'])}",
            "latitude": round(random.uniform(16.0, 30.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "system_type": system_type,
            "main_species": species,
            "secondary_species": random.sample([s for s in self.SPECIES if s != species], k=min(len([s for s in self.SPECIES if s != species]), random.randint(0, 2))),
            "water_source": random.choice(self.WATER_SOURCES),
            "total_area_hectares": round(random.uniform(0.5, 200), 2),
            "ponds_count": ponds,
            "total_water_volume_m3": round(random.uniform(500, 250000), 1),
            "annual_capacity_tons": capacity_tons,
            "current_stock_kg": round(capacity_tons * 1000 * random.uniform(0.2, 0.9), 1),
            "license_number": f"AQUA-{random.randint(100000, 999999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(-30, 730))).isoformat(),
            "environmental_permit": random.choice([True, True, False]),
            "water_recirculation_percent": random.choice([0, 20, 50, 80, 95, 99]) if "RAS" in system_type or "Biofloc" in system_type else random.randint(0, 30),
            "solar_powered": random.choice([True, False]),
            "employees_count": random.randint(2, 80),
            "hatchery_onsite": random.choice([True, False]),
            "processing_plant": random.choice([True, False]),
            "certifications": random.sample(["ASC", "BAP", "GlobalG.A.P.", "Halal", "HACCP", "ISO 22000"], k=random.randint(0, 3)),
            "established_year": random.randint(2005, 2024),
            "status": status or random.choice(["operational", "operational", "operational", "under_construction", "maintenance", "suspended"]),
        }

    @keyword("Generate Aquaculture Pond")
    def generate_aquaculture_pond(self, farm=None, pond_number=None, system_type=None, species=None, status=None):
        """Generates a pond/tank with volume, stocking, water parameters, aerators and status.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``pond_number`` (default ``None``): Optional pond number value; the default or a generated value is used when omitted.
        - ``system_type`` (default ``None``): Optional solar system type override.
        - ``species`` (default ``None``): Optional fish species override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``pond_id``, ``pond_code``, ``pond_number``, ``farm_id``, ``farm_name``, ``system_type``, ``species``, ``area_sqm``, ``average_depth_m``, ``water_volume_m3``, ``water_source``, ``stocking_capacity``, ``current_stock``, ``stocking_density_per_m3``, ``average_weight_g``, ``biomass_kg``, ``water_temperature_c``, ``dissolved_oxygen_mg_l``, ``ph``, ``salinity_ppt``, ``ammonia_mg_l``, ``nitrite_mg_l``, ``turbidity_ntu``, ``aeration_type``, ``aerators_count``, ``feeding_times``, ``daily_feed_kg``, ``last_water_change_date``, ``last_sampling_date``, ``health_status``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Aquaculture Pond |
        """
        farm = farm or self.generate_fish_farm()
        number = str(pond_number) if pond_number is not None else str(random.randint(1, 60))
        species = species or farm.get("main_species", random.choice(self.SPECIES))
        system_type = system_type or farm.get("system_type", random.choice(self.SYSTEM_TYPES))
        area = round(random.uniform(50, 5000), 1)
        depth = round(random.uniform(1.0, 4.5), 2)
        volume = round(area * depth * random.uniform(0.7, 0.95), 1)
        capacity = int(volume * random.uniform(5, 25))
        current = int(capacity * random.uniform(0.1, 0.95))
        return {
            "pond_id": f"pond_{secrets.token_hex(4)}",
            "pond_code": f"{farm.get('farm_code', 'AF')}-P{number}",
            "pond_number": number,
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "system_type": system_type,
            "species": species,
            "area_sqm": area,
            "average_depth_m": depth,
            "water_volume_m3": volume,
            "water_source": farm.get("water_source", random.choice(self.WATER_SOURCES)),
            "stocking_capacity": capacity,
            "current_stock": current,
            "stocking_density_per_m3": round(current / max(1.0, volume), 2),
            "average_weight_g": round(random.uniform(20, 1200), 1),
            "biomass_kg": round(current * random.uniform(20, 1200) / 1000.0, 1),
            "water_temperature_c": round(random.uniform(20.0, 32.0), 1),
            "dissolved_oxygen_mg_l": round(random.uniform(3.5, 9.5), 2),
            "ph": round(random.uniform(6.8, 8.6), 2),
            "salinity_ppt": round(random.uniform(0.0, 40.0), 1),
            "ammonia_mg_l": round(random.uniform(0.0, 2.5), 2),
            "nitrite_mg_l": round(random.uniform(0.0, 1.5), 2),
            "turbidity_ntu": round(random.uniform(1, 80), 1),
            "aeration_type": random.choice(["Paddlewheel", "Diffuser", "Venturi", "Waterfall", "None"]),
            "aerators_count": random.randint(0, 6),
            "feeding_times": random.sample(["06:00", "09:00", "12:00", "15:00", "18:00"], k=random.randint(1, 3)),
            "daily_feed_kg": round(current * random.uniform(0.005, 0.025), 2),
            "last_water_change_date": (date.today() - timedelta(days=random.randint(0, 14))).isoformat(),
            "last_sampling_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "health_status": random.choice(self.HEALTH_STATUSES),
            "status": status or random.choice(["active", "active", "active", "empty", "preparing", "harvesting", "maintenance"]),
            "notes": random.choice(["", "Monitor oxygen at dawn", "Reduce feed if temp high", "Net cleaning scheduled", "Algae bloom watch"]),
        }

    @keyword("Generate Stocking Batch")
    def generate_stocking_batch(self, pond=None, species=None, quantity=None, average_weight_g=None, stocking_date=None, status=None):
        """Generates a stocking batch with fry/juvenile count, weight, source and survival.

        Arguments:
        - ``pond`` (default ``None``): Optional pond value; the default or a generated value is used when omitted.
        - ``species`` (default ``None``): Optional fish species override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``average_weight_g`` (default ``None``): Optional average weight g value; the default or a generated value is used when omitted.
        - ``stocking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_number``, ``pond_id``, ``pond_code``, ``farm_id``, ``species``, ``quantity_stocked``, ``average_weight_g``, ``total_biomass_kg``, ``stocking_date``, ``age_days``, ``source``, ``hatchery_lot``, ``fry_grade``, ``size_uniformity_percent``, ``health_certificate``, ``quarantine_days``, ``current_survival_percent``, ``estimated_survivors``, ``target_harvest_weight_g``, ``expected_harvest_date``, ``feed_program``, ``transport_mortality``, ``acclimatization_minutes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Stocking Batch |
        """
        pond = pond or self.generate_aquaculture_pond()
        species = species or pond.get("species", random.choice(self.SPECIES))
        qty = int(quantity) if quantity is not None else random.randint(1000, 100000)
        avg_weight = round(float(average_weight_g), 2) if average_weight_g is not None else round(random.uniform(0.5, 25), 2)
        day = date.fromisoformat(str(stocking_date)[:10]) if stocking_date else date.today() - timedelta(days=random.randint(0, 150))
        return {
            "batch_id": f"stk_{secrets.token_hex(4)}",
            "batch_number": f"STK-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "pond_id": pond.get("pond_id"),
            "pond_code": pond.get("pond_code"),
            "farm_id": pond.get("farm_id"),
            "species": species,
            "quantity_stocked": qty,
            "average_weight_g": avg_weight,
            "total_biomass_kg": round(qty * avg_weight / 1000.0, 2),
            "stocking_date": day.isoformat(),
            "age_days": (date.today() - day).days,
            "source": random.choice(["On-site hatchery", "Partner hatchery", "Imported", "Wild caught", "Nursery transfer"]),
            "hatchery_lot": f"HL-{random.randint(100000, 999999)}",
            "fry_grade": random.choice(["A", "A", "B", "Mixed"]),
            "size_uniformity_percent": round(random.uniform(75, 98), 1),
            "health_certificate": random.choice([True, True, False]),
            "quarantine_days": random.choice([0, 7, 14, 21]),
            "current_survival_percent": round(random.uniform(65, 98), 1),
            "estimated_survivors": int(qty * random.uniform(0.65, 0.98)),
            "target_harvest_weight_g": random.choice([500, 750, 1000, 1200, 1500]),
            "expected_harvest_date": (day + timedelta(days=random.randint(120, 420))).isoformat(),
            "feed_program": random.choice(["Starter", "Grower", "Finisher", "Standard", "Intensive"]),
            "transport_mortality": random.randint(0, max(1, int(qty * 0.01))),
            "acclimatization_minutes": random.randint(15, 60),
            "status": status or random.choice(["active", "active", "active", "harvested", "transferred", "failed"]),
            "notes": random.choice(["", "Good uniform batch", "Monitor first week", "Supplier delay noted", "High survival so far"]),
        }

    @keyword("Generate Feeding Record")
    def generate_feeding_record(self, pond=None, batch=None, feed_brand=None, feed_size=None, quantity_kg=None, feed_date=None):
        """Generates a daily feeding record with quantity, frequency, feed conversion and response.

        Arguments:
        - ``pond`` (default ``None``): Optional pond value; the default or a generated value is used when omitted.
        - ``batch`` (default ``None``): Optional material batch dictionary used to link fields.
        - ``feed_brand`` (default ``None``): Optional feed brand value; the default or a generated value is used when omitted.
        - ``feed_size`` (default ``None``): Optional feed size value; the default or a generated value is used when omitted.
        - ``quantity_kg`` (default ``None``): Optional quantity kg value; the default or a generated value is used when omitted.
        - ``feed_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.

        Returns:
        Dictionary with keys: ``feeding_id``, ``feeding_number``, ``pond_id``, ``pond_code``, ``batch_id``, ``species``, ``feed_date``, ``feed_brand``, ``feed_type``, ``feed_size``, ``protein_percent``, ``quantity_kg``, ``feeding_times``, ``mouthful_observation``, ``feeding_response``, ``leftover_feed``, ``feeding_rate_percent``, ``water_temperature_c``, ``dissolved_oxygen_mg_l``, ``feed_cost``, ``currency``, ``feed_conversion_ratio``, ``operator``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Feeding Record |
        """
        pond = pond or self.generate_aquaculture_pond()
        feed_brand = feed_brand or random.choice(self.FEED_BRANDS)
        feed_size = feed_size or random.choice(self.FEED_SIZES)
        qty = round(float(quantity_kg), 2) if quantity_kg is not None else round(random.uniform(2, 80), 2)
        day = date.fromisoformat(str(feed_date)[:10]) if feed_date else date.today()
        times = random.sample(["06:00", "08:00", "10:00", "12:00", "14:00", "16:00", "18:00"], k=random.randint(1, 3))
        return {
            "feeding_id": f"fdr_{secrets.token_hex(4)}",
            "feeding_number": f"FD-{day.strftime('%y%m%d')}-{random.randint(1, 99):02d}",
            "pond_id": pond.get("pond_id"),
            "pond_code": pond.get("pond_code"),
            "batch_id": (batch or {}).get("batch_id"),
            "species": pond.get("species"),
            "feed_date": day.isoformat(),
            "feed_brand": feed_brand,
            "feed_type": random.choice(["Starter", "Grower", "Finisher", "Floating", "Sinking", "Medicated", "Organic"]),
            "feed_size": feed_size,
            "protein_percent": random.choice([28, 32, 35, 38, 40, 42, 45]),
            "quantity_kg": qty,
            "feeding_times": times,
            "mouthful_observation": random.choice(["excellent", "good", "good", "normal", "slow", "poor"]),
            "feeding_response": random.choice(["active", "active", "normal", "slow", "leftover"]),
            "leftover_feed": random.choice([False, False, False, True]),
            "feeding_rate_percent": round(random.uniform(0.5, 4.5), 2),
            "water_temperature_c": round(random.uniform(20, 32), 1),
            "dissolved_oxygen_mg_l": round(random.uniform(3.5, 9.0), 2),
            "feed_cost": round(qty * random.uniform(3, 12), 2),
            "currency": "SAR",
            "feed_conversion_ratio": round(random.uniform(1.1, 2.2), 2),
            "operator": self._person(),
            "status": random.choice(["completed", "completed", "completed", "partial", "skipped"]),
            "notes": random.choice(["", "Reduced feed due to rain", "Feed slightly increased", "Check leftover on next feeding", "Fish active at feeding"]),
        }

    @keyword("Generate Water Quality Test")
    def generate_water_quality_test(self, pond=None, farm=None, technician_name=None, test_date=None, status=None):
        """Generates a water quality test with parameters, thresholds and overall result.

        Arguments:
        - ``pond`` (default ``None``): Optional pond value; the default or a generated value is used when omitted.
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``technician_name`` (default ``None``): Optional technician name override.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_number``, ``pond_id``, ``pond_code``, ``farm_id``, ``farm_name``, ``test_date``, ``test_time``, ``technician_name``, ``temperature_c``, ``dissolved_oxygen_mg_l``, ``ph``, ``salinity_ppt``, ``ammonia_mg_l``, ``nitrite_mg_l``, ``nitrate_mg_l``, ``alkalinity_mg_l``, ``hardness_mg_l``, ``co2_mg_l``, ``transparency_cm``, ``turbidity_ntu``, ``chlorophyll_a_ug_l``, ``alerts``, ``passed``, ``overall_result``, ``corrective_action``, ``recheck_required``, ``recheck_date``, ``sample_location``, ``sensor_used``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Quality Test |
        """
        pond = pond or self.generate_aquaculture_pond()
        farm = farm or {"farm_id": pond.get("farm_id"), "name": pond.get("farm_name"), "city": random.choice(self.CITIES)}
        day = date.fromisoformat(str(test_date)[:10]) if test_date else date.today()
        temp = round(random.uniform(20.0, 33.0), 1)
        do = round(random.uniform(2.5, 9.5), 2)
        ph = round(random.uniform(6.4, 8.9), 2)
        ammonia = round(random.uniform(0.0, 3.0), 2)
        nitrite = round(random.uniform(0.0, 1.8), 2)
        salinity = round(random.uniform(0.0, 42.0), 1)
        alerts = []
        if do < 4.0:
            alerts.append("Low dissolved oxygen")
        if ph < 6.5 or ph > 8.7:
            alerts.append("pH out of range")
        if ammonia > 1.0:
            alerts.append("High ammonia")
        if nitrite > 0.5:
            alerts.append("High nitrite")
        if temp > 31.0:
            alerts.append("High temperature")
        passed = len(alerts) == 0
        return {
            "test_id": f"wqt_{secrets.token_hex(4)}",
            "test_number": f"WQ-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "pond_id": pond.get("pond_id"),
            "pond_code": pond.get("pond_code"),
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "test_date": day.isoformat(),
            "test_time": random.choice(["05:30", "06:00", "08:00", "12:00", "16:00", "18:00"]),
            "technician_name": technician_name or self._person(),
            "temperature_c": temp,
            "dissolved_oxygen_mg_l": do,
            "ph": ph,
            "salinity_ppt": salinity,
            "ammonia_mg_l": ammonia,
            "nitrite_mg_l": nitrite,
            "nitrate_mg_l": round(random.uniform(0, 80), 2),
            "alkalinity_mg_l": round(random.uniform(40, 250), 1),
            "hardness_mg_l": round(random.uniform(50, 400), 1),
            "co2_mg_l": round(random.uniform(0, 30), 1),
            "transparency_cm": random.randint(15, 180),
            "turbidity_ntu": round(random.uniform(1, 90), 1),
            "chlorophyll_a_ug_l": round(random.uniform(1, 120), 1),
            "alerts": alerts,
            "passed": passed,
            "overall_result": "pass" if passed else random.choice(["warning", "fail"]),
            "corrective_action": random.choice(["None", "Increase aeration", "Partial water exchange", "Reduce feeding", "Add probiotics", "Check filter", "Apply salt treatment"]) if alerts else "None",
            "recheck_required": not passed,
            "recheck_date": (day + timedelta(days=random.choice([1, 2, 3]))).isoformat() if not passed else None,
            "sample_location": random.choice(["Inlet", "Outlet", "Center", "Surface", "Bottom", "Near aerator"]),
            "sensor_used": random.choice(["Handheld multiparameter", "Lab kit", "Automatic probe", "Photometer"]),
            "status": status or ("completed" if passed else random.choice(["completed", "recheck_required", "out_of_spec"])),
            "notes": random.choice(["", "Water clear", "Slight algae tint", "Surface foam observed", "Odor normal"]),
        }

    @keyword("Generate Mortality Record")
    def generate_mortality_record(self, pond=None, batch=None, count=None, cause=None, record_date=None, status=None):
        """Generates a fish mortality record with count, cause, action and follow-up.

        Arguments:
        - ``pond`` (default ``None``): Optional pond value; the default or a generated value is used when omitted.
        - ``batch`` (default ``None``): Optional material batch dictionary used to link fields.
        - ``count`` (default ``None``): Number of items to generate or process.
        - ``cause`` (default ``None``): Optional cause value; the default or a generated value is used when omitted.
        - ``record_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``mortality_id``, ``record_number``, ``pond_id``, ``pond_code``, ``batch_id``, ``species``, ``record_date``, ``mortality_count``, ``estimated_biomass_loss_kg``, ``mortality_percent``, ``daily_mortality_percent``, ``cause_suspected``, ``symptoms``, ``water_quality_issue``, ``action_taken``, ``veterinary_consulted``, ``sample_sent_to_lab``, ``lab_result``, ``treatment_started``, ``expected_loss_threshold_percent``, ``escalated``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mortality Record |
        """
        pond = pond or self.generate_aquaculture_pond()
        estimated_stock = int((batch or {}).get("quantity_stocked", pond.get("current_stock", 5000)))
        count = int(count) if count is not None else random.randint(1, max(2, estimated_stock // 100))
        day = date.fromisoformat(str(record_date)[:10]) if record_date else date.today() - timedelta(days=random.randint(0, 10))
        cause = cause or random.choice(self.DISEASES)
        return {
            "mortality_id": f"mor_{secrets.token_hex(4)}",
            "record_number": f"MR-{day.strftime('%y%m%d')}-{random.randint(1, 99):02d}",
            "pond_id": pond.get("pond_id"),
            "pond_code": pond.get("pond_code"),
            "batch_id": (batch or {}).get("batch_id"),
            "species": pond.get("species"),
            "record_date": day.isoformat(),
            "mortality_count": count,
            "estimated_biomass_loss_kg": round(count * float(pond.get("average_weight_g", 100)) / 1000.0, 2),
            "mortality_percent": round(count * 100.0 / max(1, estimated_stock), 2),
            "daily_mortality_percent": round(random.uniform(0.01, 1.5), 2),
            "cause_suspected": cause,
            "symptoms": random.sample(["Loss of appetite", "Lethargy", "Surface gasping", "Skin lesions", "Fin erosion", "Swimming abnormal", "Pale gills", "None"], k=random.randint(1, 3)),
            "water_quality_issue": random.choice(["None", "Low oxygen", "High ammonia", "High temperature", "High nitrite", "Algae bloom"]),
            "action_taken": random.sample(["Removed dead fish", "Increased aeration", "Water exchange", "Reduced feeding", "Isolated affected pond", "Treated with medication", "Notified veterinarian"], k=random.randint(1, 4)),
            "veterinary_consulted": cause != "None" and random.choice([True, False]),
            "sample_sent_to_lab": cause != "None" and random.choice([True, False]),
            "lab_result": random.choice(["Pending", "Bacterial infection", "Parasitic", "Viral", "Water quality", "Negative"]) if cause != "None" else "N/A",
            "treatment_started": cause != "None" and random.choice([True, False]),
            "expected_loss_threshold_percent": 0.5,
            "escalated": round(count * 100.0 / max(1, estimated_stock), 2) > 0.5,
            "status": status or random.choice(["recorded", "under_investigation", "treated", "closed", "monitoring"]),
            "notes": random.choice(["", "Monitor next 48 hours", "Increase oxygen levels", "Check feed quality", "No abnormal behavior observed since"]),
        }

    @keyword("Generate Aquaculture Harvest")
    def generate_aquaculture_harvest(self, pond=None, batch=None, harvest_date=None, harvest_weight_kg=None, status=None):
        """Generates a harvest record with weight, count, average size, grade, price and revenue.

        Arguments:
        - ``pond`` (default ``None``): Optional pond value; the default or a generated value is used when omitted.
        - ``batch`` (default ``None``): Optional material batch dictionary used to link fields.
        - ``harvest_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``harvest_weight_kg`` (default ``None``): Optional harvest weight kg value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``harvest_id``, ``harvest_number``, ``pond_id``, ``pond_code``, ``batch_id``, ``farm_id``, ``species``, ``harvest_date``, ``harvest_weight_kg``, ``fish_count``, ``average_weight_g``, ``size_range_g``, ``grade``, ``quality_score``, ``survival_percent``, ``feed_conversion_ratio``, ``harvest_method``, ``buyer_type``, ``buyer_name``, ``price_per_kg``, ``revenue``, ``currency``, ``payment_status``, ``cold_chain_temp_c``, ``ice_added``, ``transport_method``, ``certificate_issued``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Aquaculture Harvest |
        """
        pond = pond or self.generate_aquaculture_pond()
        day = date.fromisoformat(str(harvest_date)[:10]) if harvest_date else date.today() - timedelta(days=random.randint(0, 20))
        weight = round(float(harvest_weight_kg), 2) if harvest_weight_kg is not None else round(random.uniform(50, 5000), 2)
        avg_weight = round(random.uniform(300, 1500), 1)
        count = int(weight * 1000 / max(1.0, avg_weight))
        price_per_kg = round(random.uniform(12, 65), 2)
        revenue = round(weight * price_per_kg, 2)
        grade = random.choice(self.HARVEST_GRADES)
        return {
            "harvest_id": f"hrv_{secrets.token_hex(5)}",
            "harvest_number": f"HRV-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "pond_id": pond.get("pond_id"),
            "pond_code": pond.get("pond_code"),
            "batch_id": (batch or {}).get("batch_id"),
            "farm_id": pond.get("farm_id"),
            "species": pond.get("species"),
            "harvest_date": day.isoformat(),
            "harvest_weight_kg": weight,
            "fish_count": count,
            "average_weight_g": avg_weight,
            "size_range_g": f"{max(50, int(avg_weight - 150))}-{int(avg_weight + 200)}",
            "grade": grade,
            "quality_score": random.randint(70, 100),
            "survival_percent": round(random.uniform(70, 96), 1),
            "feed_conversion_ratio": round(random.uniform(1.1, 2.0), 2),
            "harvest_method": random.choice(["Netting", "Draining", "Pumping", "Partial harvest", "Selective harvest"]),
            "buyer_type": random.choice(["Wholesaler", "Retail chain", "Processing plant", "Restaurant", "Direct sale", "Export"]),
            "buyer_name": random.choice(["Saudi Fish Market Co.", "Gulf Seafood Distribution", "Red Sea Retail", "Local Wholesaler", "Export Buyer"]),
            "price_per_kg": price_per_kg,
            "revenue": revenue,
            "currency": "SAR",
            "payment_status": random.choice(["paid", "paid", "partial", "pending"]),
            "cold_chain_temp_c": round(random.uniform(-1, 4), 1),
            "ice_added": random.choice([True, True, False]),
            "transport_method": random.choice(["Refrigerated truck", "Insulated van", "Seafood reefer", "Local pickup"]),
            "certificate_issued": random.choice([True, True, False]),
            "status": status or random.choice(["planned", "in_progress", "completed", "completed", "sold", "exported", "processing"]),
            "notes": random.choice(["", "Good grade A harvest", "Partial harvest; rest retained", "Buyer requested larger size", "High demand batch"]),
        }
