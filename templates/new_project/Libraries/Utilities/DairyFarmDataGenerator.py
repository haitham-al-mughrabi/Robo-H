import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DairyFarmDataGenerator:
    """
    Robot Framework library for dairy-farm test data: farms, dairy cows, milking
    sessions, milk tank readings, feed rations, veterinary checks, milk pickups
    and processor invoices.

    Examples:
    | ${farm}= | Generate Dairy Farm | city=Riyadh |
    | ${cow}= | Generate Dairy Cow | breed=Holstein |
    | ${milking}= | Generate Milking Session | cow=${cow} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATTLE_BREEDS = ["Holstein Friesian", "Jersey", "Brown Swiss", "Guernsey", "Ayrshire", "Simmental", "Montbeliarde", "Normande", "Local Breed", "Crossbreed"]
    PRODUCT_TYPES = ["Raw Milk", "Pasteurized Milk", "UHT Milk", "Labneh", "Yogurt", "Cream", "Butter", "Cheese", "Powdered Milk", "Whey"]
    MILK_GRADES = ["Grade A", "Grade A", "Grade A", "Grade B", "Organic Grade A", "Premium Raw"]
    FARM_STATUSES = ["active", "active", "active", "expanding", "quarantine", "suspended", "renovation", "inactive"]
    COW_STATUSES = ["lactating", "lactating", "lactating", "dry", "pregnant", "fresh", "sick", "quarantine", "heifer", "retired", "sold"]
    FEED_INGREDIENTS = ["Alfalfa Hay", "Corn Silage", "Wheat Straw", "Barley Grain", "Corn Grain", "Soybean Meal", "Cottonseed", "Beet Pulp", "Mineral Mix", "Limestone", "Salt", "Whey", "Brewers Grain", "Vitamin Premix"]
    VET_CHECK_TYPES = ["Routine Herd Check", "Pregnancy Diagnosis", "Mastitis Check", "Hoof Trimming", "Vaccination", "Deworming", "Milk Quality Test", "Sick Cow Exam", "Breeding Soundness"]
    MILKING_PARLORS = ["Rotary Milking 60-stall", "Parallel Milking 2x20", "Herringbone 2x12", "Herringbone 2x8", "Tandem Parlor", "Robotic Milking Unit 1", "Robotic Milking Unit 2"]
    MILK_TANK_TYPES = ["Bulk Cooler Tank", "Vertical Milk Tank", "Horizontal Milk Tank", "Insulated Storage Tank"]
    COLLECTION_ROUTES = ["North Route", "South Route", "East Route", "West Route", "Factory Direct Route", "City Retail Route"]
    INSPECTION_RESULTS = ["passed", "passed", "passed", "passed", "needs_attention", "failed"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    FARM_NAMES = ["Al Noor Dairy Farm", "Riyadh Milk Farm", "Green Pastures Dairy", "Al Sahra Dairy", "Golden Milk Farms", "Desert Fresh Dairy", "Al Wadi Dairy", "Modern Dairy Estates"]
    COW_NAMES = ["Daisy", "Bella", "Luna", "Rosie", "Buttercup", "Molly", "Ruby", "Hazel", "Clover", "Pearl", "Mabel", "Flora", "Ginger", "Jasmine", "Olive", "Sandy", "Nora", "Lulu"]
    PROCESSORS = ["Al Noor Dairy", "Almarai", "Saudia Dairy", "Nadec", "Al Safi Danone", "Riyadh Milk Co.", "Local Cheese Maker", "Gulf Dairy Processor"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(DairyFarmDataGenerator.FIRST_NAMES)} {random.choice(DairyFarmDataGenerator.LAST_NAMES)}"

    @keyword("Get Dairy Cattle Breeds")
    def get_dairy_cattle_breeds(self):
        """Returns supported dairy cattle breeds.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dairy Cattle Breeds |
        """
        return list(self.CATTLE_BREEDS)

    @keyword("Get Dairy Product Types")
    def get_dairy_product_types(self):
        """Returns supported dairy product types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dairy Product Types |
        """
        return list(self.PRODUCT_TYPES)

    @keyword("Generate Dairy Farm")
    def generate_dairy_farm(self, name=None, city=None, herd_size=None, status=None):
        """Generates a dairy farm with herd, milking parlour, tanks, licenses, production and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``herd_size`` (default ``None``): Optional herd size value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``farm_id``, ``farm_code``, ``name``, ``owner_name``, ``farm_manager``, ``city``, ``address``, ``area_hectares``, ``established_year``, ``herd_size``, ``milking_cows``, ``dry_cows``, ``heifers``, ``calves``, ``breed_mix``, ``milking_parlor``, ``milking_sessions_day``, ``milking_interval_hours``, ``milk_tanks_count``, ``milk_tank_capacity_liters``, ``bulk_tank_temperature_c``, ``average_daily_milk_liters``, ``average_yield_per_cow_liters``, ``milk_fat_percent``, ``milk_protein_percent``, ``somatic_cell_count_thousand``, ``milk_grade``, ``products``, ``pasture_hectares``, ``barn_type``, ``cooling_system``, ``automated_milking``, ``robotic_units``, ``feed_mixers``, ``tractors``, ``staff_count``, ``veterinarian``, ``nutritionist``, ``milk_buyer``, ``milk_price_per_liter``, ``organic_certified``, ``halal_certified``, ``food_safety_certified``, ``license_number``, ``license_expiry``, ``veterinary_health_certificate``, ``water_well``, ``solar_panels``, ``biogas_system``, ``quality_rating``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dairy Farm |
        """
        city = city or random.choice(self.CITIES)
        herd = int(herd_size) if herd_size is not None else random.choice([100, 200, 400, 800, 1500, 3000, 5000])
        name = name or f"{random.choice(self.FARM_NAMES)} {city}"
        return {
            "farm_id": f"dfrm_{secrets.token_hex(4)}",
            "farm_code": f"DF-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "farm_manager": self._person(),
            "city": city,
            "address": f"{random.choice(['Highway 40 Farm Road', 'Al Kharj Road', 'Dirab Road', 'Tabuk Agricultural Road'])}, {city}",
            "area_hectares": round(random.uniform(10, 500), 1),
            "established_year": random.randint(1995, 2023),
            "herd_size": herd,
            "milking_cows": int(herd * random.uniform(0.55, 0.8)),
            "dry_cows": int(herd * random.uniform(0.05, 0.15)),
            "heifers": int(herd * random.uniform(0.1, 0.2)),
            "calves": int(herd * random.uniform(0.08, 0.18)),
            "breed_mix": random.sample(self.CATTLE_BREEDS, k=random.randint(1, 3)),
            "milking_parlor": random.choice(self.MILKING_PARLORS),
            "milking_sessions_day": random.choice([2, 2, 2, 3]),
            "milking_interval_hours": random.choice([8, 12, 12]),
            "milk_tanks_count": random.randint(1, 8),
            "milk_tank_capacity_liters": random.choice([2000, 5000, 10000, 20000, 30000, 50000]),
            "bulk_tank_temperature_c": round(random.uniform(2.5, 4.5), 1),
            "average_daily_milk_liters": round(herd * random.uniform(18, 32), 1),
            "average_yield_per_cow_liters": round(random.uniform(18, 36), 1),
            "milk_fat_percent": round(random.uniform(3.4, 4.4), 2),
            "milk_protein_percent": round(random.uniform(3.0, 3.6), 2),
            "somatic_cell_count_thousand": random.randint(80, 450),
            "milk_grade": random.choice(self.MILK_GRADES),
            "products": random.sample(self.PRODUCT_TYPES, k=random.randint(2, 5)),
            "pasture_hectares": round(random.uniform(5, 150), 1),
            "barn_type": random.choice(["Free-stall Barn", "Tie-stall Barn", "Compost-bedded Pack", "Robotic Barn", "Open Lot"]),
            "cooling_system": random.choice(["Misters & Fans", "Evaporative Cooling", "Cross Ventilation", "Mechanical Ventilation"]),
            "automated_milking": random.choice([False, False, True]),
            "robotic_units": random.randint(0, 6) if random.choice([False, True]) else 0,
            "feed_mixers": random.randint(1, 5),
            "tractors": random.randint(1, 20),
            "staff_count": random.randint(5, 120),
            "veterinarian": random.choice(["In-house Vet", "Al Noor Vet", "Gulf Livestock Clinic", "Mobile Dairy Vet"]),
            "nutritionist": self._person(),
            "milk_buyer": random.choice(self.PROCESSORS),
            "milk_price_per_liter": round(random.uniform(1.4, 2.8), 2),
            "organic_certified": random.choice([False, False, False, True]),
            "halal_certified": random.choice([True, True, False]),
            "food_safety_certified": random.choice([True, True, False]),
            "license_number": f"DFL-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(-20, 600))).isoformat(),
            "veterinary_health_certificate": random.choice([True, True, False]),
            "water_well": random.choice([True, True, False]),
            "solar_panels": random.choice([False, False, True]),
            "biogas_system": random.choice([False, False, True]),
            "quality_rating": round(random.uniform(3.8, 5.0), 1),
            "currency": "SAR",
            "status": status or random.choice(self.FARM_STATUSES),
            "notes": random.choice(["", "Modern robotic parlor", "Expanding to new barn", "Premium milk producer", "Halal export certified", "Awaiting vet audit"]),
        }

    @keyword("Generate Dairy Cow")
    def generate_dairy_cow(self, farm=None, breed=None, cow_name=None, status=None):
        """Generates a dairy cow with tag, breed, pedigree, milk yield, health, breeding and status.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``breed`` (default ``None``): Optional breed value; the default or a generated value is used when omitted.
        - ``cow_name`` (default ``None``): Optional cow name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``cow_id``, ``tag_number``, ``name``, ``breed``, ``gender``, ``date_of_birth``, ``age_months``, ``age_years``, ``farm_id``, ``farm_name``, ``city``, ``sire_id``, ``dam_tag``, ``genetic_line``, ``a2_genotype``, ``ear_tag``, ``rfid_number``, ``weight_kg``, ``body_condition_score``, ``color``, ``horned``, ``lactation_number``, ``days_in_milk``, ``days_pregnant``, ``pregnancy_status``, ``expected_calving_date``, ``expected_yield_liters_day``, ``peak_yield_liters``, ``average_fat_percent``, ``average_protein_percent``, ``last_milking_yield_liters``, ``somatic_cell_count_thousand``, ``health_status``, ``mastitis_history``, ``lameness_score``, ``vaccinations_valid``, ``last_vet_check_date``, ``last_hoof_trim_date``, ``breeding_method``, ``last_breeding_date``, ``feed_ration_name``, ``feed_kg_day``, ``water_liters_day``, ``milking_frequency``, ``milking_parlor``, ``purchase_price``, ``insurance_value``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dairy Cow |
        """
        farm = farm or self.generate_dairy_farm()
        breed = breed or random.choice(farm.get("breed_mix", self.CATTLE_BREEDS))
        if breed not in self.CATTLE_BREEDS:
            breed = "Holstein Friesian"
        cow_name = cow_name or random.choice(self.COW_NAMES)
        age_months = random.randint(24, 120)
        born = date.today() - timedelta(days=age_months * 30)
        status_value = status or random.choice(self.COW_STATUSES)
        lactating = status_value in ("lactating", "fresh")
        yield_per_day = round(random.uniform(18, 42), 1) if lactating else 0.0
        return {
            "cow_id": f"dcow_{secrets.token_hex(4)}",
            "tag_number": f"COW-{random.randint(10000, 99999)}",
            "name": cow_name,
            "breed": breed,
            "gender": "Female",
            "date_of_birth": born.isoformat(),
            "age_months": age_months,
            "age_years": round(age_months / 12.0, 1),
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "city": farm.get("city"),
            "sire_id": f"BULL-{random.randint(1000, 9999)}",
            "dam_tag": f"COW-{random.randint(10000, 99999)}",
            "genetic_line": random.choice(["High Production", "High Fat", "A2A2 Genetics", "Longevity", "Heat Tolerance", "Mastitis Resistance", "Local Adapted"]),
            "a2_genotype": random.choice(["A2A2", "A1A2", "A1A1", "Unknown"]),
            "ear_tag": f"ET-{random.randint(10000, 99999)}",
            "rfid_number": f"985{random.randint(100000000000, 999999999999)}",
            "weight_kg": random.randint(400, 820),
            "body_condition_score": random.choice([2.5, 3.0, 3.0, 3.25, 3.5, 3.75, 4.0]),
            "color": random.choice(["Black & White", "Brown", "White", "Red & White", "Brindle", "Black"]),
            "horned": random.choice([False, False, True]),
            "lactation_number": random.randint(0, 7),
            "days_in_milk": random.randint(0, 330) if lactating else 0,
            "days_pregnant": random.randint(0, 220) if status_value in ("pregnant", "lactating") and random.choice([True, False]) else 0,
            "pregnancy_status": "pregnant" if random.choice([True, False]) else "open",
            "expected_calving_date": (date.today() + timedelta(days=random.randint(5, 260))).isoformat() if random.choice([True, False]) else None,
            "expected_yield_liters_day": yield_per_day,
            "peak_yield_liters": round(random.uniform(25, 55), 1) if lactating else 0.0,
            "average_fat_percent": round(random.uniform(3.4, 4.5), 2),
            "average_protein_percent": round(random.uniform(2.9, 3.7), 2),
            "last_milking_yield_liters": round(yield_per_day * random.uniform(0.4, 0.6), 1) if lactating else 0.0,
            "somatic_cell_count_thousand": random.randint(40, 650) if lactating else None,
            "health_status": random.choice(["healthy", "healthy", "healthy", "healthy", "mastitis_watch", "mastitis", "lameness", "ketosis_history", "recovering"]),
            "mastitis_history": random.choice([False, False, False, True]),
            "lameness_score": random.choice([0, 0, 0, 1, 1, 2, 3]),
            "vaccinations_valid": random.choice([True, True, True, False]),
            "last_vet_check_date": (date.today() - timedelta(days=random.randint(1, 60))).isoformat(),
            "last_hoof_trim_date": (date.today() - timedelta(days=random.randint(7, 120))).isoformat(),
            "breeding_method": random.choice(["Artificial Insemination", "AI with Sexed Semen", "Natural Service", "Embryo Transfer"]),
            "last_breeding_date": (date.today() - timedelta(days=random.randint(10, 300))).isoformat() if random.choice([True, False]) else None,
            "feed_ration_name": random.choice(["High Production Mix", "Standard Lactating Mix", "Dry Cow Mix", "Fresh Cow Mix", "Heifer Grower", "Custom Mix"]),
            "feed_kg_day": round(random.uniform(15, 30), 1) if lactating else round(random.uniform(8, 18), 1),
            "water_liters_day": random.randint(50, 130),
            "milking_frequency": "2x" if random.choice([True, True, False]) else "3x",
            "milking_parlor": farm.get("milking_parlor"),
            "purchase_price": round(random.uniform(4000, 18000), 2) if random.choice([False, True]) else 0.0,
            "insurance_value": round(random.uniform(5000, 20000), 2),
            "currency": "SAR",
            "status": status_value,
            "notes": random.choice(["", "Top producing cow", "Needs hoof trim", "Gentle in parlor", "A2A2 bull calf potential", "Monitor SCC"]),
        }

    @keyword("Generate Milking Session")
    def generate_milking_session(self, cow=None, farm=None, milking_number=None, status=None):
        """Generates a milking session record with parlour, yield, fat/protein, SCC, duration and status.

        Arguments:
        - ``cow`` (default ``None``): Optional cow value; the default or a generated value is used when omitted.
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``milking_number`` (default ``None``): Optional milking number value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``milking_id``, ``session_number``, ``cow_id``, ``cow_tag``, ``cow_name``, ``cow_breed``, ``farm_id``, ``farm_name``, ``city``, ``milking_number``, ``milking_shift``, ``milking_parlor``, ``station_number``, ``start_time``, ``end_time``, ``duration_minutes``, ``milking_mode``, ``operator_name``, ``milk_yield_liters``, ``milk_flow_rate_liters_min``, ``milk_temperature_c``, ``milk_color``, ``milk_odor``, ``clots_or_flakes``, ``blood_visible``, ``udder_cleanliness``, ``teat_dipping_done``, ``pre_milking_stimulation_seconds``, ``udder_health_score``, ``somatic_cell_count_thousand``, ``fat_percent``, ``protein_percent``, ``lactose_percent``, ``conductivity_ms``, ``kicking_events``, ``milking_issue``, ``tank_assigned``, ``grade``, ``passed_quality_check``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Milking Session |
        """
        cow = cow or self.generate_dairy_cow()
        farm = farm or self.generate_dairy_farm(city=cow.get("city"))
        start = self._now() - timedelta(hours=random.randint(1, 24))
        duration = round(random.uniform(4, 15), 1)
        yield_l = round(random.uniform(5, 30), 1)
        return {
            "milking_id": f"dmlk_{secrets.token_hex(5)}",
            "session_number": f"MLK-{start.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "cow_id": cow.get("cow_id"),
            "cow_tag": cow.get("tag_number"),
            "cow_name": cow.get("name"),
            "cow_breed": cow.get("breed"),
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "city": farm.get("city"),
            "milking_number": int(milking_number) if milking_number is not None else random.choice([1, 2, 3]),
            "milking_shift": random.choice(["Morning", "Afternoon", "Evening", "Night"]),
            "milking_parlor": farm.get("milking_parlor", "Herringbone 2x8"),
            "station_number": random.randint(1, 24),
            "start_time": self._iso(start),
            "end_time": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "milking_mode": random.choice(["Cluster", "Cluster", "Robotic", "Hand"]),
            "operator_name": self._person(),
            "milk_yield_liters": yield_l,
            "milk_flow_rate_liters_min": round(yield_l / max(1.0, duration), 2),
            "milk_temperature_c": round(random.uniform(36.5, 39.0), 1),
            "milk_color": random.choice(["white", "white", "white", "creamy", "slightly_yellow", "watery"]),
            "milk_odor": random.choice(["normal", "normal", "normal", "fruity", "off"]),
            "clots_or_flakes": random.choice([False, False, False, True]),
            "blood_visible": random.choice([False, False, False, True]),
            "udder_cleanliness": random.choice(["clean", "clean", "clean", "dirty", "wet"]),
            "teat_dipping_done": random.choice([True, True, True, False]),
            "pre_milking_stimulation_seconds": random.randint(0, 60),
            "udder_health_score": random.choice([1, 1, 1, 2, 2, 3, 4]),
            "somatic_cell_count_thousand": random.randint(40, 600),
            "fat_percent": round(random.uniform(3.2, 4.6), 2),
            "protein_percent": round(random.uniform(2.8, 3.8), 2),
            "lactose_percent": round(random.uniform(4.5, 5.1), 2),
            "conductivity_ms": round(random.uniform(4.5, 7.5), 2),
            "kicking_events": random.randint(0, 5),
            "milking_issue": random.choice(["None", "None", "None", "Slow letdown", "Cluster slipped", "No milk letdown", "Agitation"]),
            "tank_assigned": random.choice(["Tank 1", "Tank 2", "Tank 3", "Bulk Cooler 1"]),
            "grade": random.choice(self.MILK_GRADES),
            "passed_quality_check": random.choice([True, True, True, False]),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "completed", "aborted"]),
            "notes": random.choice(["", "Normal milking", "Slightly slow letdown", "Cow calm", "Check for mastitis", "Yield below average for cow"]),
        }

    @keyword("Generate Milk Tank Reading")
    def generate_milk_tank_reading(self, farm=None, tank_number=None, status=None):
        """Generates a bulk milk tank reading with volume, temperature, quality tests, agitation and status.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``tank_number`` (default ``None``): Optional tank number value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``reading_id``, ``reading_number``, ``farm_id``, ``farm_name``, ``city``, ``tank_id``, ``tank_number``, ``tank_capacity_liters``, ``reading_datetime``, ``milk_volume_liters``, ``fill_percent``, ``milk_temperature_c``, ``target_temperature_c``, ``temperature_in_range``, ``milk_pH``, ``fat_percent``, ``protein_percent``, ``lactose_percent``, ``total_solids_percent``, ``snf_percent``, ``freezing_point_c``, ``somatic_cell_count_thousand``, ``total_bacterial_count_thousand``, ``antibiotic_residue``, ``inhibitor_test``, ``milk_grade``, ``agitation_interval_minutes``, ``last_agitation_time``, ``tank_cleaning_last_done``, ``cooling_compressor_ok``, ``tank_level_sensor_ok``, ``samples_taken``, ``chilled_by``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Milk Tank Reading |
        """
        farm = farm or self.generate_dairy_farm()
        tank_number = tank_number or random.choice(["Tank 1", "Tank 2", "Tank 3", "Bulk Cooler 1", "Bulk Cooler 2"])
        taken = self._now() - timedelta(hours=random.randint(0, 24))
        capacity = int(farm.get("milk_tank_capacity_liters", 15000))
        volume = round(capacity * random.uniform(0.25, 0.95), 1)
        temp = round(random.uniform(1.5, 6.0), 1)
        return {
            "reading_id": f"dmtk_{secrets.token_hex(5)}",
            "reading_number": f"TKR-{taken.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "city": farm.get("city"),
            "tank_id": f"dtank_{secrets.token_hex(3)}",
            "tank_number": tank_number,
            "tank_capacity_liters": capacity,
            "reading_datetime": self._iso(taken),
            "milk_volume_liters": volume,
            "fill_percent": round(volume * 100.0 / max(1, capacity), 1),
            "milk_temperature_c": temp,
            "target_temperature_c": 4.0,
            "temperature_in_range": temp <= 4.5,
            "milk_pH": round(random.uniform(6.5, 6.9), 2),
            "fat_percent": round(random.uniform(3.3, 4.4), 2),
            "protein_percent": round(random.uniform(3.0, 3.7), 2),
            "lactose_percent": round(random.uniform(4.5, 5.0), 2),
            "total_solids_percent": round(random.uniform(11.8, 13.4), 2),
            "snf_percent": round(random.uniform(8.2, 9.2), 2),
            "freezing_point_c": round(random.uniform(-0.56, -0.51), 3),
            "somatic_cell_count_thousand": random.randint(80, 400),
            "total_bacterial_count_thousand": random.randint(5, 120),
            "antibiotic_residue": random.choice([False, False, False, True]),
            "inhibitor_test": random.choice(["negative", "negative", "negative", "positive"]),
            "milk_grade": random.choice(self.MILK_GRADES),
            "agitation_interval_minutes": random.choice([5, 10, 15, 20]),
            "last_agitation_time": self._iso(taken - timedelta(minutes=random.randint(1, 30))),
            "tank_cleaning_last_done": (taken.date() - timedelta(days=random.randint(0, 1))).isoformat(),
            "cooling_compressor_ok": random.choice([True, True, True, False]),
            "tank_level_sensor_ok": random.choice([True, True, False]),
            "samples_taken": random.sample(["Micro sample", "Residue sample", "Fat/protein sample", "Shelf life sample"], k=random.randint(1, 3)),
            "chilled_by": random.choice(["Bulk Tank Cooler", "Pre-cooling Plate", "Ice Bank", "Plate Cooler"]),
            "currency": "SAR",
            "status": status or random.choice(["normal", "normal", "normal", "temperature_alert", "quality_hold", "collected", "cleaning"]),
            "notes": random.choice(["", "All parameters within spec", "Temperature slightly high", "Awaiting pickup", "Antibiotic test negative", "Agitator checked"]),
        }

    @keyword("Generate Feed Ration")
    def generate_feed_ration(self, farm=None, group_name=None, status=None):
        """Generates a feed ration with ingredients, quantities, cost, nutrition values and status.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``group_name`` (default ``None``): Radio button group name attribute.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``ration_id``, ``ration_code``, ``name``, ``farm_id``, ``farm_name``, ``herd_group``, ``group_size``, ``ingredients``, ``ingredients_count``, ``total_kg_per_cow_day``, ``dry_matter_kg_day``, ``dry_matter_percent``, ``cost_per_cow_day``, ``herd_daily_cost``, ``currency``, ``crude_protein_percent``, ``metabolizable_energy_mj``, ``net_energy_lactation``, ``neutral_detergent_fiber_percent``, ``acid_detergent_fiber_percent``, ``starch_percent``, ``sugar_percent``, ``calcium_percent``, ``phosphorus_percent``, ``forage_percent``, ``mixer_wagon``, ``mixing_time_minutes``, ``feeding_times_day``, ``refused_feed_kg``, ``formulated_by``, ``approved_by``, ``effective_from``, ``next_review_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Feed Ration |
        """
        farm = farm or self.generate_dairy_farm()
        group_name = group_name or random.choice(["Lactating High", "Lactating Mid", "Lactating Low", "Dry Cows", "Fresh Cows", "Heifers", "Calves", "Bulls"])
        ingredients = []
        total_kg = 0.0
        for ingredient, base in random.sample([("Alfalfa Hay", 4.0), ("Corn Silage", 12.0), ("Wheat Straw", 2.5), ("Barley Grain", 4.0), ("Corn Grain", 3.5), ("Soybean Meal", 2.5), ("Cottonseed", 1.5), ("Beet Pulp", 2.0), ("Mineral Mix", 0.3), ("Limestone", 0.2), ("Salt", 0.1), ("Brewers Grain", 3.0)], k=random.randint(3, 7)):
            kg = round(base * random.uniform(0.8, 1.3), 2)
            cost_per_kg = round(random.uniform(0.7, 3.5), 2)
            ingredients.append({"ingredient": ingredient, "kg_per_cow_day": kg, "cost_per_kg": cost_per_kg, "cost_per_cow_day": round(kg * cost_per_kg, 2)})
            total_kg += kg
        cost_per_cow = round(sum(i["cost_per_cow_day"] for i in ingredients), 2)
        return {
            "ration_id": f"drat_{secrets.token_hex(4)}",
            "ration_code": f"RAT-{random.randint(1000, 9999)}",
            "name": f"{group_name} Ration",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "herd_group": group_name,
            "group_size": random.randint(10, 500),
            "ingredients": ingredients,
            "ingredients_count": len(ingredients),
            "total_kg_per_cow_day": round(total_kg, 2),
            "dry_matter_kg_day": round(total_kg * random.uniform(0.46, 0.58), 2),
            "dry_matter_percent": round(random.uniform(46, 58), 1),
            "cost_per_cow_day": cost_per_cow,
            "herd_daily_cost": round(cost_per_cow * random.randint(10, 500), 2),
            "currency": "SAR",
            "crude_protein_percent": round(random.uniform(15.5, 19.0), 1),
            "metabolizable_energy_mj": round(random.uniform(10.0, 12.2), 1),
            "net_energy_lactation": round(random.uniform(1.45, 1.75), 2),
            "neutral_detergent_fiber_percent": round(random.uniform(26, 34), 1),
            "acid_detergent_fiber_percent": round(random.uniform(17, 23), 1),
            "starch_percent": round(random.uniform(20, 28), 1),
            "sugar_percent": round(random.uniform(3, 7), 1),
            "calcium_percent": round(random.uniform(0.6, 0.95), 2),
            "phosphorus_percent": round(random.uniform(0.35, 0.55), 2),
            "forage_percent": round(random.uniform(45, 65), 1),
            "mixer_wagon": random.choice(["Mixer 1", "Mixer 2", "Mixer 3"]),
            "mixing_time_minutes": random.randint(4, 12),
            "feeding_times_day": random.choice([2, 3, 4]),
            "refused_feed_kg": round(random.uniform(0.1, 2.5), 1),
            "formulated_by": self._person(),
            "approved_by": self._person(),
            "effective_from": (date.today() - timedelta(days=random.randint(0, 60))).isoformat(),
            "next_review_date": (date.today() + timedelta(days=random.randint(7, 60))).isoformat(),
            "status": status or random.choice(["draft", "active", "active", "active", "trial", "discontinued"]),
            "notes": random.choice(["", "High energy for fresh cows", "Reduce cost with local forage", "Good palatability", "Monitor refusal", "New mineral premix"]),
        }

    @keyword("Generate Dairy Vet Check")
    def generate_dairy_vet_check(self, farm=None, cow=None, check_type=None, status=None):
        """Generates a dairy veterinary/health check record with findings, treatment, withdrawal and status.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``cow`` (default ``None``): Optional cow value; the default or a generated value is used when omitted.
        - ``check_type`` (default ``None``): Optional check type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``vet_check_id``, ``record_number``, ``farm_id``, ``farm_name``, ``city``, ``cow_id``, ``cow_tag``, ``cow_name``, ``check_type``, ``check_date``, ``veterinarian``, ``veterinary_clinic``, ``temperature_c``, ``heart_rate_bpm``, ``respiratory_rate_bpm``, ``rumen_movement_per_minute``, ``body_condition_score``, ``weight_kg``, ``diagnosis``, ``severity``, ``findings``, ``pregnancy_days``, ``treatments``, ``medications``, ``milk_withdrawal_days``, ``meat_withdrawal_days``, ``withdrawal_end_date``, ``milk_discarded``, ``sick_cow_isolated``, ``lab_sample_taken``, ``lab_result``, ``follow_up_required``, ``follow_up_date``, ``cost``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dairy Vet Check |
        """
        farm = farm or self.generate_dairy_farm()
        cow = cow or self.generate_dairy_cow(farm=farm)
        check_type = check_type or random.choice(self.VET_CHECK_TYPES)
        if check_type not in self.VET_CHECK_TYPES:
            check_type = "Routine Herd Check"
        check_date = date.today() - timedelta(days=random.randint(0, 20)) if random.choice([True, True, False]) else date.today() + timedelta(days=random.randint(1, 10))
        healthy = check_type in ("Routine Herd Check", "Pregnancy Diagnosis", "Vaccination", "Deworming", "Breeding Soundness") and random.choice([True, True, False])
        treatment = [] if healthy else random.sample(["Antibiotic", "Anti-inflammatory", "Intramammary tube", "Hoof block", "IV fluids", "Vitamin injection", "Electrolytes"], k=random.randint(1, 2))
        return {
            "vet_check_id": f"dvet_{secrets.token_hex(4)}",
            "record_number": f"DV-{check_date.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "city": farm.get("city"),
            "cow_id": cow.get("cow_id"),
            "cow_tag": cow.get("tag_number"),
            "cow_name": cow.get("name"),
            "check_type": check_type,
            "check_date": check_date.isoformat(),
            "veterinarian": self._person(),
            "veterinary_clinic": random.choice(["In-house Vet", "Al Noor Vet", "Gulf Livestock Clinic", "Mobile Dairy Vet", "Riyadh Veterinary Center"]),
            "temperature_c": round(random.uniform(38.2, 40.2), 1),
            "heart_rate_bpm": random.randint(48, 84),
            "respiratory_rate_bpm": random.randint(18, 40),
            "rumen_movement_per_minute": random.randint(0, 4),
            "body_condition_score": random.choice([2.5, 3.0, 3.25, 3.5, 3.75, 4.0]),
            "weight_kg": random.randint(400, 820),
            "diagnosis": random.choice(["Healthy", "Healthy", "Pregnancy confirmed", "Pregnancy not confirmed", "Mastitis", "Subclinical mastitis", "Lameness", "Metritis", "Ketosis", "Milk fever", "Bloat", "Foot rot", "Respiratory infection", "Healthy with minor hoof wear"]),
            "severity": random.choice(["none", "none", "mild", "moderate", "severe"]) if not healthy else "none",
            "findings": random.choice(["", "All vitals normal", "Minor hoof overgrowth", "SCC elevated", "Left hind quarter firm", "Rumen sounds reduced", "Clear eyes and good appetite"]),
            "pregnancy_days": random.randint(30, 250) if check_type == "Pregnancy Diagnosis" and random.choice([True, False]) else None,
            "treatments": treatment,
            "medications": random.sample(["Amoxicillin", "Oxytetracycline", "Meloxicam", "Flunixin", "Calcium borogluconate", "Multivitamin", "Probiotics"], k=random.randint(0, 2)),
            "milk_withdrawal_days": random.choice([0, 0, 3, 5, 7, 14]) if treatment else 0,
            "meat_withdrawal_days": random.choice([0, 0, 0, 7, 14, 28]) if treatment else 0,
            "withdrawal_end_date": (check_date + timedelta(days=random.choice([3, 5, 7, 14]))).isoformat() if treatment else None,
            "milk_discarded": bool(treatment) and random.choice([True, False]),
            "sick_cow_isolated": not healthy and random.choice([True, False]),
            "lab_sample_taken": random.choice([True, False]),
            "lab_result": random.choice(["Normal", "Elevated SCC", "Positive culture", "Negative culture", "Pending"]),
            "follow_up_required": not healthy or random.choice([False, False, True]),
            "follow_up_date": (check_date + timedelta(days=random.choice([2, 3, 7, 14]))).isoformat() if not healthy or random.choice([False, True]) else None,
            "cost": round(random.uniform(50, 1500), 2),
            "currency": "SAR",
            "status": status or ("completed" if check_date <= date.today() else random.choice(["scheduled", "scheduled", "confirmed"])),
            "notes": random.choice(["", "Cow responded well", "Recheck in 3 days", "Discard milk per protocol", "Monitor appetite", "Vaccination card updated"]),
        }

    @keyword("Generate Milk Pickup")
    def generate_milk_pickup(self, farm=None, tank=None, days_from_now=None, status=None):
        """Generates a milk pickup with tank, volume, temperature, sample, route, driver, receipt and status.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``tank`` (default ``None``): Optional tank value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``pickup_id``, ``pickup_number``, ``farm_id``, ``farm_name``, ``city``, ``farm_address``, ``tank_number``, ``tank_id``, ``pickup_date``, ``pickup_time``, ``route``, ``buyer_processor``, ``driver_name``, ``driver_phone``, ``truck_plate``, ``truck_tank_capacity_liters``, ``volume_liters``, ``temperature_c``, ``temperature_accepted``, ``milk_grade``, ``samples_taken``, ``antibiotic_test``, ``milk_odor``, ``milk_color``, ``clots_found``, ``quality_inspection``, ``price_per_liter``, ``total_value``, ``currency``, ``accepted``, ``rejection_reason``, ``weight_ticket_number``, ``seal_number``, ``tank_washed_after``, ``cow_farm_owner_signature``, ``driver_signature``, ``receipt_issued``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Milk Pickup |
        """
        farm = farm or self.generate_dairy_farm()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-2, 0, 0, 1, 2, 3, 5, 7]))
        volume = round(random.uniform(500, float(farm.get("milk_tank_capacity_liters", 15000)) * 0.9), 1)
        price = float(farm.get("milk_price_per_liter", 2.1))
        value = round(volume * price, 2)
        return {
            "pickup_id": f"dmpk_{secrets.token_hex(5)}",
            "pickup_number": f"MP-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "city": farm.get("city"),
            "farm_address": farm.get("address"),
            "tank_number": (tank or {}).get("tank_number") or random.choice(["Tank 1", "Tank 2", "Bulk Cooler 1"]),
            "tank_id": (tank or {}).get("tank_id") or f"dtank_{secrets.token_hex(3)}",
            "pickup_date": day.isoformat(),
            "pickup_time": random.choice(["06:00", "07:00", "08:00", "09:00", "14:00", "16:00", "20:00"]),
            "route": random.choice(self.COLLECTION_ROUTES),
            "buyer_processor": farm.get("milk_buyer", random.choice(self.PROCESSORS)),
            "driver_name": self._person(),
            "driver_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "truck_plate": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د', 'ر'])}",
            "truck_tank_capacity_liters": random.choice([10000, 15000, 20000, 25000, 30000]),
            "volume_liters": volume,
            "temperature_c": round(random.uniform(2.0, 5.5), 1),
            "temperature_accepted": random.choice([True, True, True, False]),
            "milk_grade": random.choice(self.MILK_GRADES),
            "samples_taken": random.sample(["Lab sample", "Antibiotic sample", "Fat/protein sample", "Retention sample"], k=random.randint(1, 3)),
            "antibiotic_test": random.choice(["negative", "negative", "negative", "positive"]),
            "milk_odor": random.choice(["normal", "normal", "normal", "off"]),
            "milk_color": random.choice(["white", "white", "normal", "slightly yellow"]),
            "clots_found": random.choice([False, False, False, True]),
            "quality_inspection": random.choice(self.INSPECTION_RESULTS),
            "price_per_liter": price,
            "total_value": value,
            "currency": "SAR",
            "accepted": random.choice([True, True, True, False]),
            "rejection_reason": random.choice([None, None, None, "Temperature above limit", "Antibiotic positive", "Milk grade B", "Contamination suspected", "Volume mismatch"]),
            "weight_ticket_number": f"WT-{random.randint(100000, 999999)}",
            "seal_number": f"SEAL-{random.randint(100000, 999999)}",
            "tank_washed_after": random.choice([True, True, False]),
            "cow_farm_owner_signature": random.choice([True, True, False]),
            "driver_signature": random.choice([True, True, False]),
            "receipt_issued": random.choice([True, True, False]),
            "status": status or ("completed" if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "in_transit", "completed", "collected", "rejected", "cancelled"])),
            "notes": random.choice(["", "Smooth pickup", "Driver waited at gate", "Tank sample taken", "Milk accepted at processor", "Need tank cleaning record"]),
        }

    @keyword("Generate Dairy Invoice")
    def generate_dairy_invoice(self, farm=None, processor=None, period_days=None, discount_percent=None, status=None):
        """Generates a dairy processor invoice with milk volumes, quality bonuses, deductions, VAT and status.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``processor`` (default ``None``): Optional processor value; the default or a generated value is used when omitted.
        - ``period_days`` (default ``None``): Optional number of days covered by the report.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``farm_id``, ``farm_name``, ``city``, ``processor_name``, ``period_start``, ``period_end``, ``period_days``, ``milk_liters_grade_a``, ``milk_liters_grade_b``, ``milk_liters_rejected``, ``total_liters_accepted``, ``avg_fat_percent``, ``avg_protein_percent``, ``avg_somatic_cell_count``, ``avg_bacteria_count``, ``base_price_per_liter``, ``base_amount``, ``quality_bonus``, ``fat_bonus``, ``volume_bonus``, ``grade_b_adjustment``, ``transport_fee``, ``lab_fees``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``issue_date``, ``due_date``, ``payment_method``, ``payment_status``, ``pickup_count``, ``quality_rating``, ``processor_contact``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dairy Invoice |
        """
        farm = farm or self.generate_dairy_farm()
        processor = processor or farm.get("milk_buyer", random.choice(self.PROCESSORS))
        days = int(period_days) if period_days is not None else random.choice([7, 15, 30])
        end = date.today()
        start = end - timedelta(days=days)
        price = float(farm.get("milk_price_per_liter", 2.1))
        grade_a_liters = round(random.uniform(500, 80000), 1)
        grade_b_liters = round(random.uniform(0, 5000), 1)
        rejected_liters = round(random.uniform(0, 1200), 1) if random.choice([False, False, True]) else 0.0
        base_amount = round(grade_a_liters * price, 2)
        quality_bonus = round(base_amount * random.choice([0.0, 0.0, 0.02, 0.03, 0.05]), 2)
        fat_bonus = round(base_amount * random.choice([0.0, 0.0, 0.01, 0.02]), 2)
        volume_bonus = round(base_amount * random.choice([0.0, 0.0, 0.01, 0.03]), 2)
        grade_b_adjustment = round(grade_b_liters * price * 0.85, 2)
        transport_fee = round(random.uniform(0, 3500), 2)
        lab_fees = round(random.uniform(0, 900), 2)
        subtotal = round(base_amount + quality_bonus + fat_bonus + volume_bonus + grade_b_adjustment - transport_fee - lab_fees, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 0.0, 2.0, 5.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2) if random.choice([False, True]) else 0.0
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        return {
            "invoice_id": f"dinv_{secrets.token_hex(5)}",
            "invoice_number": f"DINV-{end.year}-{random.randint(10000, 99999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "city": farm.get("city"),
            "processor_name": processor,
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "period_days": days,
            "milk_liters_grade_a": grade_a_liters,
            "milk_liters_grade_b": grade_b_liters,
            "milk_liters_rejected": rejected_liters,
            "total_liters_accepted": round(grade_a_liters + grade_b_liters, 1),
            "avg_fat_percent": round(random.uniform(3.4, 4.4), 2),
            "avg_protein_percent": round(random.uniform(3.0, 3.7), 2),
            "avg_somatic_cell_count": random.randint(80, 380),
            "avg_bacteria_count": random.randint(5, 80),
            "base_price_per_liter": price,
            "base_amount": base_amount,
            "quality_bonus": quality_bonus,
            "fat_bonus": fat_bonus,
            "volume_bonus": volume_bonus,
            "grade_b_adjustment": grade_b_adjustment,
            "transport_fee": transport_fee,
            "lab_fees": lab_fees,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "currency": "SAR",
            "issue_date": end.isoformat(),
            "due_date": (end + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "payment_method": random.choice(["Bank Transfer", "Cheque", "Direct Deposit"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "pickup_count": random.randint(2, 60),
            "quality_rating": random.choice(["A+", "A", "A", "B", "C"]),
            "processor_contact": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Quality bonus applied", "Milk rejection deduction applied", "Payment via bank transfer", "Statement attached", "Dispute over SCC result"]),
        }
