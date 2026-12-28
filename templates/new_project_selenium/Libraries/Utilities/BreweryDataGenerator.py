import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BreweryDataGenerator:
    """
    Robot Framework library for craft-brewery test data: breweries, recipes,
    brewing batches, tanks, quality tests, kegs, distribution orders, taproom
    orders and tours.

    Examples:
    | ${brewery}= | Generate Brewery | city=Riyadh |
    | ${recipe}= | Generate Beer Recipe | style=IPA |
    | ${batch}= | Generate Brewing Batch | recipe=${recipe} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BEER_STYLES = ["IPA", "Hazy IPA", "Double IPA", "Pilsner", "Lager", "Wheat Beer", "Saison", "Stout", "Porter", "Amber Ale", "Pale Ale", "Session IPA", "Sour Ale", "Belgian Blonde", "Barleywine", "Non-Alcoholic Lager", "Non-Alcoholic IPA"]
    TANK_TYPES = ["Brew Kettle", "Mash Tun", "Lauter Tun", "Whirlpool", "Fermenter", "Unitank", "Bright Tank", "Brite Tank", "Conditioning Tank", "Glycol Jacket Tank"]
    BATCH_STATUSES = ["planned", "brewing", "mashing", "boiling", "fermenting", "conditioning", "dry_hopping", "packaging", "completed", "completed", "failed", "cancelled"]
    KEG_SIZES = [20, 30, 50, 15, 10, 5]
    PACKAGING_TYPES = ["Keg", "Can", "Bottle", "Growler", "Crowler", "Draft Line"]
    MALTS = ["Pilsner Malt", "Pale Ale Malt", "Munich Malt", "Vienna Malt", "Wheat Malt", "Crystal 60", "Chocolate Malt", "Roasted Barley", "Oat Malt", "Rye Malt", "Carapils"]
    HOPS = ["Cascade", "Citra", "Mosaic", "Amarillo", "Simcoe", "Centennial", "Saaz", "Hallertau", "Galaxy", "Nelson Sauvin", "Chinook", "East Kent Goldings"]
    YEASTS = ["US-05 American Ale", "S-04 English Ale", "W-34/70 Lager", "WB-06 Wheat", "Belgian Saison", "Voss Kveik", "Nottingham Ale", "Brettanomyces"]
    PACKAGING_FORMATS = ["Keg 20L", "Keg 30L", "Keg 50L", "Can 330ml", "Can 440ml", "Bottle 330ml", "Bottle 500ml", "Growler 1L"]
    QC_TESTS = ["Original Gravity", "Final Gravity", "ABV", "IBU", "pH", "Color SRM", "Dissolved Oxygen", "Microbiology", "Carbonation", "Turbidity", "Diacetyl", "Shelf Life"]
    CUSTOMER_TYPES = ["Restaurant", "Cafe", "Hotel", "Bar", "Event Venue", "Distributor", "Retail Chain", "Private Event"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Industrial Area"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    BREWERY_NAMES = ["Desert Brewing Co.", "Riyadh Craft Brewery", "Red Sea Brew Works", "Oasis Brew House", "Nomad Brewing", "Al Noor Craft Brews", "Dune Brewery", "Copper Kettle Brewing"]
    BEER_NAMES = ["Desert Gold", "Dune Rider", "Coral Bay IPA", "Midnight Stout", "Oasis Wheat", "Red Sea Pilsner", "Sandstorm IPA", "Camel Trail Amber", "Horizon Lager", "Moonlit Porter", "Spice Route Saison", "Green Palm Pale Ale"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BreweryDataGenerator.FIRST_NAMES)} {random.choice(BreweryDataGenerator.LAST_NAMES)}"

    @keyword("Get Beer Styles")
    def get_beer_styles(self):
        """Returns supported beer styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Beer Styles |
        """
        return list(self.BEER_STYLES)

    @keyword("Get Brewery Tank Types")
    def get_brewery_tank_types(self):
        """Returns supported brewery tank types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Brewery Tank Types |
        """
        return list(self.TANK_TYPES)

    @keyword("Generate Brewery")
    def generate_brewery(self, name=None, city=None, capacity_hectoliters=None, status=None):
        """Generates a brewery with capacity, equipment, taproom, licenses and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``capacity_hectoliters`` (default ``None``): Optional capacity hectoliters value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``brewery_id``, ``brewery_code``, ``name``, ``city``, ``district``, ``address``, ``founded_year``, ``founder_name``, ``head_brewer``, ``capacity_hectoliters_year``, ``annual_production_hectoliters``, ``fermenters_count``, ``bright_tanks_count``, ``kegs_owned``, ``beer_styles``, ``core_recipes_count``, ``seasonal_recipes_count``, ``taproom``, ``taproom_seats``, ``restaurant``, ``tour_available``, ``growler_fills``, ``packaging_formats``, ``distribution_radius_km``, ``craft_beer_license``, ``license_expiry``, ``municipal_permit``, ``food_safety_certified``, ``sustainability_rating``, ``water_usage_hl_per_hl``, ``keg_return_rate_percent``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Brewery |
        """
        city = city or random.choice(self.CITIES)
        capacity = float(capacity_hectoliters) if capacity_hectoliters is not None else random.choice([50, 100, 200, 500, 1000, 2500, 5000])
        return {
            "brewery_id": f"brw_{secrets.token_hex(4)}",
            "brewery_code": f"BRW-{city[:3].upper()}-{random.randint(100, 999)}",
            "name": name or random.choice(self.BREWERY_NAMES),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Industrial Road'])}, {city}",
            "founded_year": random.randint(2010, 2025),
            "founder_name": self._person(),
            "head_brewer": self._person(),
            "capacity_hectoliters_year": capacity,
            "annual_production_hectoliters": round(capacity * random.uniform(0.4, 0.95), 1),
            "fermenters_count": random.randint(2, 20),
            "bright_tanks_count": random.randint(1, 12),
            "kegs_owned": random.randint(20, 1500),
            "beer_styles": random.sample(self.BEER_STYLES, k=random.randint(2, 6)),
            "core_recipes_count": random.randint(1, 12),
            "seasonal_recipes_count": random.randint(0, 8),
            "taproom": random.choice([True, True, False]),
            "taproom_seats": random.randint(0, 180) if random.random() < 0.8 else 0,
            "restaurant": random.choice([False, False, True]),
            "tour_available": random.choice([True, True, False]),
            "growler_fills": random.choice([True, False]),
            "packaging_formats": random.sample(self.PACKAGING_FORMATS, k=random.randint(2, 5)),
            "distribution_radius_km": random.randint(10, 600),
            "craft_beer_license": f"CB-{random.randint(100000, 999999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(-20, 500))).isoformat(),
            "municipal_permit": f"MUN-{random.randint(10000, 99999)}",
            "food_safety_certified": random.choice([True, True, False]),
            "sustainability_rating": round(random.uniform(1, 5), 1),
            "water_usage_hl_per_hl": round(random.uniform(2.5, 5.5), 1),
            "keg_return_rate_percent": round(random.uniform(65, 98), 1),
            "currency": "SAR",
            "rating": round(random.uniform(3.8, 5.0), 1),
            "reviews_count": random.randint(10, 2000),
            "status": status or random.choice(["active", "active", "active", "expanding", "renovation", "seasonal", "closed"]),
            "notes": random.choice(["", "New canning line", "Taproom expansion", "Award-winning IPA", "Tour bookings growing", "Seasonal collaboration planned"]),
        }

    @keyword("Generate Beer Recipe")
    def generate_beer_recipe(self, brewery=None, style=None, abv=None, status=None):
        """Generates a beer recipe with target OG/FG, ABV, IBU, SRM, malts, hops, yeast and status.

        Arguments:
        - ``brewery`` (default ``None``): Optional brewery value; the default or a generated value is used when omitted.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``abv`` (default ``None``): Optional abv value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``recipe_id``, ``recipe_code``, ``recipe_name``, ``style``, ``brewery_id``, ``brewery_name``, ``batch_size_liters``, ``target_abv_percent``, ``target_og``, ``target_fg``, ``target_ibu``, ``target_srm``, ``color``, ``fermentation_temperature_c``, ``fermentation_days``, ``conditioning_days``, ``boil_minutes``, ``malts``, ``hops``, ``yeast``, ``water_profile``, ``bitterness_ratio``, ``gluten_free``, ``vegan``, ``seasonal``, ``competition_award``, ``brewed_count``, ``target_cost_per_liter``, ``currency``, ``status``, ``notes``, ``name``, ``kg``, ``grams``, ``addition``.

        Example:
        | ${result}= | Generate Beer Recipe |
        """
        brewery = brewery or self.generate_brewery()
        style = style or random.choice(self.BEER_STYLES)
        if style not in self.BEER_STYLES:
            style = "Pale Ale"
        target_abv = float(abv) if abv is not None else round(random.uniform(0.0, 9.5), 1)
        if "Non-Alcoholic" in style:
            target_abv = 0.5
        og = round(1.040 + target_abv * random.uniform(0.006, 0.009), 3)
        fg = round(1.008 + (og - 1.04) * random.uniform(0.15, 0.3), 3)
        ibu = random.randint(8, 85)
        if style in ("Stout", "Porter"):
            ibu = random.randint(25, 50)
        elif style in ("IPA", "Hazy IPA", "Double IPA"):
            ibu = random.randint(35, 90)
        elif style in ("Lager", "Pilsner", "Wheat Beer"):
            ibu = random.randint(12, 35)
        return {
            "recipe_id": f"brc_{secrets.token_hex(4)}",
            "recipe_code": f"REC-{random.randint(10000, 99999)}",
            "recipe_name": f"{random.choice(self.BEER_NAMES)} {style}",
            "style": style,
            "brewery_id": brewery.get("brewery_id"),
            "brewery_name": brewery.get("name"),
            "batch_size_liters": random.choice([500, 1000, 2000, 5000, 10000, 20000]),
            "target_abv_percent": target_abv,
            "target_og": og,
            "target_fg": fg,
            "target_ibu": ibu,
            "target_srm": random.randint(2, 45),
            "color": random.choice(["Straw", "Gold", "Amber", "Copper", "Brown", "Black"]),
            "fermentation_temperature_c": round(random.uniform(10, 24), 1),
            "fermentation_days": random.randint(7, 28),
            "conditioning_days": random.randint(3, 30),
            "boil_minutes": random.choice([60, 75, 90, 120]),
            "malts": [{"name": name, "kg": round(random.uniform(5, 220), 1)} for name in random.sample(self.MALTS, k=random.randint(1, 4))],
            "hops": [{"name": name, "grams": random.randint(20, 1800), "addition": random.choice(["60 min", "30 min", "15 min", "5 min", "Whirlpool", "Dry Hop"])} for name in random.sample(self.HOPS, k=random.randint(1, 4))],
            "yeast": random.choice(self.YEASTS),
            "water_profile": random.choice(["Soft", "Balanced", "Burton", "Pilsen", "Dublin", "High Chloride", "High Sulfate"]),
            "bitterness_ratio": round(ibu / max(0.1, (og - 1.0) * 1000), 2),
            "gluten_free": random.choice([False, False, False, True]),
            "vegan": random.choice([True, True, False]),
            "seasonal": random.choice([False, False, False, True]),
            "competition_award": random.choice([None, None, None, "Gold - Regional", "Silver - National", "People's Choice"]),
            "brewed_count": random.randint(0, 60),
            "target_cost_per_liter": round(random.uniform(1.8, 8.5), 2),
            "currency": "SAR",
            "status": status or random.choice(["draft", "draft", "test_batch", "approved", "approved", "active", "seasonal", "archived"]),
            "notes": random.choice(["", "Dry hop on day 4", "Increase bittering slightly", "Popular summer recipe", "Award winner", "Use local malt blend"]),
        }

    @keyword("Generate Brewing Batch")
    def generate_brewing_batch(self, recipe=None, brewery=None, status=None):
        """Generates a brewing batch with tank, dates, gravity, efficiency, yield, losses and status.

        Arguments:
        - ``recipe`` (default ``None``): Optional recipe value; the default or a generated value is used when omitted.
        - ``brewery`` (default ``None``): Optional brewery value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_number``, ``recipe_id``, ``recipe_name``, ``style``, ``brewery_id``, ``brewery_name``, ``batch_size_liters``, ``actual_volume_liters``, ``brew_date``, ``brew_day``, ``brewer``, ``assistant_brewer``, ``mash_temperature_c``, ``mash_duration_minutes``, ``boil_duration_minutes``, ``brewhouse_efficiency_percent``, ``original_gravity``, ``final_gravity``, ``target_abv_percent``, ``actual_abv_percent``, ``target_ibu``, ``fermentation_temperature_c``, ``fermentation_tank``, ``bright_tank``, ``yeast``, ``dry_hopped``, ``dry_hop_date``, ``fermentation_days_actual``, ``oxygenation_level_ppm``, ``water_volume_liters``, ``losses_liters``, ``packaged_volume_liters``, ``packaging_format``, ``kegs_filled``, ``cans_filled``, ``cost_per_liter``, ``total_cost``, ``currency``, ``quality_status``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Brewing Batch |
        """
        recipe = recipe or self.generate_beer_recipe()
        brewery = brewery or self.generate_brewery()
        brewed = date.today() - timedelta(days=random.randint(0, 45))
        batch_size = float(recipe.get("batch_size_liters", 1000))
        og = float(recipe.get("target_og", 1.055)) + random.uniform(-0.004, 0.004)
        fg = float(recipe.get("target_fg", 1.012)) + random.uniform(-0.002, 0.002)
        abv = round((og - fg) * 131.25, 1)
        status_value = status or random.choice(self.BATCH_STATUSES)
        packaged = status_value in ("completed",)
        packaging_format = random.choice(self.PACKAGING_FORMATS) if packaged else None
        return {
            "batch_id": f"brb_{secrets.token_hex(5)}",
            "batch_number": f"B-{brewed.strftime('%y%V')}-{random.randint(100, 999)}",
            "recipe_id": recipe.get("recipe_id"),
            "recipe_name": recipe.get("recipe_name"),
            "style": recipe.get("style"),
            "brewery_id": brewery.get("brewery_id"),
            "brewery_name": brewery.get("name"),
            "batch_size_liters": batch_size,
            "actual_volume_liters": round(batch_size * random.uniform(0.82, 0.98), 1),
            "brew_date": brewed.isoformat(),
            "brew_day": brewed.strftime("%A"),
            "brewer": self._person(),
            "assistant_brewer": self._person(),
            "mash_temperature_c": round(random.uniform(62, 68), 1),
            "mash_duration_minutes": random.randint(45, 90),
            "boil_duration_minutes": random.choice([60, 75, 90, 120]),
            "brewhouse_efficiency_percent": round(random.uniform(68, 88), 1),
            "original_gravity": round(og, 3),
            "final_gravity": round(fg, 3) if status_value in ("conditioning", "packaging", "completed", "failed") else None,
            "target_abv_percent": recipe.get("target_abv_percent"),
            "actual_abv_percent": abv if fg else None,
            "target_ibu": recipe.get("target_ibu"),
            "fermentation_temperature_c": recipe.get("fermentation_temperature_c"),
            "fermentation_tank": random.choice(["FV-1", "FV-2", "FV-3", "FV-4", "Unitank 1", "Unitank 2", "Tank A", "Tank B"]),
            "bright_tank": random.choice(["BT-1", "BT-2", "BT-3", "Tank C"]) if status_value in ("conditioning", "packaging", "completed") else None,
            "yeast": recipe.get("yeast"),
            "dry_hopped": random.choice([True, False]) if "IPA" in str(recipe.get("style")) else random.choice([False, False, True]),
            "dry_hop_date": (brewed + timedelta(days=random.randint(3, 8))).isoformat() if random.random() < 0.4 else None,
            "fermentation_days_actual": random.randint(7, 30) if status_value in ("packaging", "completed") else None,
            "oxygenation_level_ppm": random.randint(6, 14),
            "water_volume_liters": round(batch_size * random.uniform(1.1, 1.4), 1),
            "losses_liters": round(batch_size * random.uniform(0.03, 0.12), 1),
            "packaged_volume_liters": round(float(recipe.get("batch_size_liters", 1000)) * random.uniform(0.78, 0.94), 1) if packaged else 0.0,
            "packaging_format": packaging_format,
            "kegs_filled": random.randint(1, 40) if packaging_format and "Keg" in packaging_format else 0,
            "cans_filled": random.randint(100, 4000) if packaged else 0,
            "cost_per_liter": round(random.uniform(1.5, 7.5), 2),
            "total_cost": round(batch_size * random.uniform(1.5, 7.5), 2),
            "currency": "SAR",
            "quality_status": random.choice(["pending", "passed", "passed", "passed", "hold", "failed"]) if status_value in ("packaging", "completed") else "pending",
            "status": status_value,
            "notes": random.choice(["", "Smooth brew day", "Slight efficiency drop", "Extended fermentation", "Tank dry-hop aroma strong", "Packaging scheduled tomorrow"]),
        }

    @keyword("Generate Fermentation Tank")
    def generate_fermentation_tank(self, brewery=None, tank_type=None, capacity_liters=None, status=None):
        """Generates a brewery tank with type, capacity, material, cooling, sensors and status.

        Arguments:
        - ``brewery`` (default ``None``): Optional brewery value; the default or a generated value is used when omitted.
        - ``tank_type`` (default ``None``): Optional tank type override; a realistic value is chosen when omitted.
        - ``capacity_liters`` (default ``None``): Optional bin capacity in litres.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tank_id``, ``tank_code``, ``tank_type``, ``brewery_id``, ``brewery_name``, ``manufacturer``, ``material``, ``capacity_liters``, ``working_capacity_liters``, ``current_volume_liters``, ``fill_percent``, ``diameter_mm``, ``height_mm``, ``jacketed``, ``glycol_cooling``, ``insulated``, ``pressure_rated_psi``, ``manway_count``, ``dry_hop_port``, ``sample_valve``, ``carbonation_stone``, ``sight_glass``, ``temperature_sensor``, ``pressure_gauge``, ``current_temperature_c``, ``current_batch_id``, ``last_cleaning_date``, ``last_inspection_date``, ``next_inspection_date``, ``cip_system``, ``purchase_year``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fermentation Tank |
        """
        brewery = brewery or self.generate_brewery()
        tank_type = tank_type or random.choice(self.TANK_TYPES)
        if tank_type not in self.TANK_TYPES:
            tank_type = "Unitank"
        capacity = float(capacity_liters) if capacity_liters is not None else random.choice([500, 1000, 1500, 2000, 3000, 5000, 10000])
        current = round(capacity * random.uniform(0.0, 0.95), 1)
        return {
            "tank_id": f"brt_{secrets.token_hex(4)}",
            "tank_code": random.choice(["FV-1", "FV-2", "FV-3", "FV-4", "FV-5", "BT-1", "BT-2", "BT-3", "MT-1", "KT-1"]),
            "tank_type": tank_type,
            "brewery_id": brewery.get("brewery_id"),
            "brewery_name": brewery.get("name"),
            "manufacturer": random.choice(["Ss Brewtech", "Specific Mechanical", "Premier Stainless", "Craft Kettle", "ABE", "DME", "Local Fabrication"]),
            "material": random.choice(["304 Stainless Steel", "316 Stainless Steel", "Stainless Steel"]),
            "capacity_liters": capacity,
            "working_capacity_liters": round(capacity * random.uniform(0.8, 0.9), 1),
            "current_volume_liters": current,
            "fill_percent": round(current * 100.0 / capacity, 1),
            "diameter_mm": random.randint(600, 3200),
            "height_mm": random.randint(1200, 5000),
            "jacketed": random.choice([True, True, True, False]),
            "glycol_cooling": random.choice([True, True, True, False]),
            "insulated": random.choice([True, True, False]),
            "pressure_rated_psi": random.choice([15, 20, 30, 45, 60]),
            "manway_count": random.choice([1, 1, 2]),
            "dry_hop_port": random.choice([True, True, False]),
            "sample_valve": random.choice([True, True, False]),
            "carbonation_stone": tank_type in ("Bright Tank", "Brite Tank", "Unitank") and random.choice([True, True, False]),
            "sight_glass": random.choice([True, False]),
            "temperature_sensor": random.choice([True, True, False]),
            "pressure_gauge": random.choice([True, True, False]),
            "current_temperature_c": round(random.uniform(-1, 25), 1) if current > 0 else round(random.uniform(15, 24), 1),
            "current_batch_id": f"brb_{secrets.token_hex(3)}" if current > 0 else None,
            "last_cleaning_date": (date.today() - timedelta(days=random.randint(0, 20))).isoformat(),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(0, 90))).isoformat(),
            "next_inspection_date": (date.today() + timedelta(days=random.randint(1, 180))).isoformat(),
            "cip_system": random.choice([True, True, False]),
            "purchase_year": random.randint(2010, 2025),
            "status": status or random.choice(["idle", "idle", "in_use", "fermenting", "conditioning", "cleaning", "maintenance", "decommissioned"]),
            "notes": random.choice(["", "New tank installed", "Needs pressure test", "Cooling jacket service scheduled", "Dedicated IPA tank", "Reserved for seasonal brew"]),
        }

    @keyword("Generate Quality Control Test")
    def generate_quality_control_test(self, batch=None, test_type=None, status=None):
        """Generates a brewery QC test with parameters, measured value, spec limits, result and status.

        Arguments:
        - ``batch`` (default ``None``): Optional material batch dictionary used to link fields.
        - ``test_type`` (default ``None``): Optional driving test type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``qc_test_id``, ``test_number``, ``batch_id``, ``batch_number``, ``recipe_name``, ``brewery_name``, ``test_type``, ``sample_point``, ``tested_at``, ``analyst``, ``instrument``, ``value``, ``unit``, ``spec_min``, ``spec_max``, ``passed``, ``result``, ``deviation``, ``sample_temperature_c``, ``reagent_lot``, ``calibration_due_date``, ``retest_required``, ``retest_date``, ``corrective_action``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Quality Control Test |
        """
        batch = batch or self.generate_brewing_batch()
        test_type = test_type or random.choice(self.QC_TESTS)
        if test_type not in self.QC_TESTS:
            test_type = "ABV"
        specs = {
            "Original Gravity": (1.04, 1.09, round(float(batch.get("original_gravity", 1.055)) + random.uniform(-0.002, 0.002), 3), "SG"),
            "Final Gravity": (1.008, 1.025, round(float(batch.get("final_gravity") or batch.get("target_fg", 1.012)) + random.uniform(-0.002, 0.002), 3), "SG"),
            "ABV": (0.0, 10.0, round(float(batch.get("actual_abv_percent") or batch.get("target_abv_percent", 5.5)) + random.uniform(-0.3, 0.3), 1), "%"),
            "IBU": (5, 90, random.randint(10, 85), "IBU"),
            "pH": (3.8, 4.8, round(random.uniform(3.9, 4.7), 2), "pH"),
            "Color SRM": (2, 45, random.randint(2, 44), "SRM"),
            "Dissolved Oxygen": (0, 150, random.randint(5, 180), "ppb"),
            "Microbiology": (0, 10, random.randint(0, 12), "CFU/mL"),
            "Carbonation": (2.0, 2.9, round(random.uniform(1.8, 3.1), 2), "vol"),
            "Turbidity": (0, 50, random.randint(1, 55), "NTU"),
            "Diacetyl": (0, 30, random.randint(0, 35), "ppb"),
            "Shelf Life": (60, 365, random.randint(45, 380), "days"),
        }
        low, high, value, unit = specs[test_type]
        passed = low <= float(value) <= high
        tested = self._now() - timedelta(days=random.randint(0, 20), hours=random.randint(0, 23))
        return {
            "qc_test_id": f"brqc_{secrets.token_hex(4)}",
            "test_number": f"QC-{tested.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "batch_id": batch.get("batch_id"),
            "batch_number": batch.get("batch_number"),
            "recipe_name": batch.get("recipe_name"),
            "brewery_name": batch.get("brewery_name"),
            "test_type": test_type,
            "sample_point": random.choice(["Brewhouse", "Fermenter", "Bright Tank", "Canning Line", "Final Product", "Retained Sample"]),
            "tested_at": self._iso(tested),
            "analyst": self._person(),
            "instrument": random.choice(["Anton Paar DMA 35", "Density Meter", "pH Meter", "Spectrophotometer", "Dissolved Oxygen Meter", "Turbidity Meter", "GC Analyzer", "Micro Lab Incubator"]),
            "value": value,
            "unit": unit,
            "spec_min": low,
            "spec_max": high,
            "passed": passed,
            "result": "pass" if passed else "fail",
            "deviation": round(float(value) - (low + high) / 2.0, 3),
            "sample_temperature_c": round(random.uniform(4, 22), 1),
            "reagent_lot": f"LOT-{random.randint(10000, 99999)}",
            "calibration_due_date": (date.today() + timedelta(days=random.randint(-10, 90))).isoformat(),
            "retest_required": not passed,
            "retest_date": (tested.date() + timedelta(days=random.choice([1, 2, 3, 7]))).isoformat() if not passed else None,
            "corrective_action": random.choice([None, None, "Recheck instrument calibration", "Hold batch pending review", "Recalibrate pH meter", "Extend conditioning", "Filter again"]) if not passed else None,
            "status": status or random.choice(["pending", "completed", "completed", "completed", "repeat_required", "reviewed", "approved"]),
            "notes": random.choice(["", "Within specification", "Recheck performed", "Passed after adjustment", "Investigate high value", "Recorded in batch file"]),
        }

    @keyword("Generate Keg")
    def generate_keg(self, batch=None, size_liters=None, status=None):
        """Generates a keg record with size, fill date, location, deposit, tracking and status.

        Arguments:
        - ``batch`` (default ``None``): Optional material batch dictionary used to link fields.
        - ``size_liters`` (default ``None``): Optional size liters value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``keg_id``, ``keg_number``, ``barcode``, ``brewery_id``, ``brewery_name``, ``batch_id``, ``batch_number``, ``beer_name``, ``style``, ``size_liters``, ``material``, ``fill_date``, ``best_before_date``, ``fill_temperature_c``, ``carbonation_volumes``, ``weight_empty_kg``, ``weight_filled_kg``, ``deposit_amount``, ``currency``, ``current_location``, ``current_customer``, ``last_location_update``, ``pallet_number``, ``damaged``, ``cleanliness``, ``use_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Keg |
        """
        batch = batch or self.generate_brewing_batch()
        size = int(size_liters) if size_liters is not None else random.choice(self.KEG_SIZES)
        filled = date.today() - timedelta(days=random.randint(0, 45))
        return {
            "keg_id": f"brk_{secrets.token_hex(4)}",
            "keg_number": f"KEG-{random.randint(100000, 999999)}",
            "barcode": f"KEG{random.randint(100000000000, 999999999999)}",
            "brewery_id": f"brw_{secrets.token_hex(3)}",
            "brewery_name": batch.get("brewery_name"),
            "batch_id": batch.get("batch_id"),
            "batch_number": batch.get("batch_number"),
            "beer_name": batch.get("recipe_name"),
            "style": batch.get("style"),
            "size_liters": size,
            "material": random.choice(["Stainless Steel", "Aluminum", "Steel"]),
            "fill_date": filled.isoformat(),
            "best_before_date": (filled + timedelta(days=random.randint(30, 120))).isoformat(),
            "fill_temperature_c": round(random.uniform(0, 5), 1),
            "carbonation_volumes": round(random.uniform(2.2, 2.8), 2),
            "weight_empty_kg": round(random.uniform(5, 18), 1),
            "weight_filled_kg": round(random.uniform(5, 18) + size * 1.01, 1),
            "deposit_amount": round(random.uniform(150, 450), 2),
            "currency": "SAR",
            "current_location": random.choice(["Cold Room", "Warehouse", "Taproom", "Customer Location", "In Transit", "Returned", "Missing"]),
            "current_customer": random.choice([None, None, "Al Noor Restaurant", "Gulf Hotel", "City Cafe", "Event Venue", "Distributor"]),
            "last_location_update": self._iso(self._now() - timedelta(days=random.randint(0, 7))),
            "pallet_number": f"PLT-{random.randint(10, 999)}" if random.random() < 0.4 else None,
            "damaged": random.choice([False, False, False, True]),
            "cleanliness": random.choice(["clean", "clean", "needs_cleaning", "sanitized"]),
            "use_count": random.randint(1, 80),
            "status": status or random.choice(["filled", "filled", "in_stock", "in_transit", "delivered", "empty", "returned", "cleaning", "damaged", "retired"]),
            "notes": random.choice(["", "Return by end of week", "Customer delivery receipt signed", "Pressure checked", "Needs label", "Dent on chime"]),
        }

    @keyword("Generate Beer Distribution Order")
    def generate_beer_distribution_order(self, brewery=None, customer_name=None, kegs_count=None, status=None):
        """Generates a distribution order with customer, kegs/cans, delivery, pricing, VAT and status.

        Arguments:
        - ``brewery`` (default ``None``): Optional brewery value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``kegs_count`` (default ``None``): Optional number of kegs items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``brewery_id``, ``brewery_name``, ``customer_name``, ``customer_type``, ``customer_contact``, ``customer_phone``, ``delivery_address``, ``city``, ``order_date``, ``requested_delivery_date``, ``delivery_window``, ``kegs_count``, ``keg_size_liters``, ``keg_style``, ``keg_unit_price``, ``keg_total``, ``cases_count``, ``case_format``, ``case_unit_price``, ``case_total``, ``subtotal``, ``discount``, ``delivery_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``payment_terms``, ``delivery_method``, ``driver_name``, ``vehicle_plate``, ``keg_deposit_total``, ``empty_kegs_to_collect``, ``delivery_notes``, ``signed_proof``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Beer Distribution Order |
        """
        brewery = brewery or self.generate_brewery()
        customer_name = customer_name or random.choice(["Al Noor Restaurant", "Gulf Hotel", "City Cafe", "Riyadh Event Venue", "Blue Bottle Bar", "Regional Distributor", "Retail Chain"])
        kegs = int(kegs_count) if kegs_count is not None else random.randint(1, 20)
        keg_price = round(random.uniform(350, 900), 2)
        keg_total = round(kegs * keg_price, 2)
        cases = random.randint(0, 40)
        case_price = round(random.uniform(120, 360), 2)
        case_total = round(cases * case_price, 2)
        subtotal = round(keg_total + case_total, 2)
        delivery_fee = round(random.uniform(0, 450), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + delivery_fee + vat, 2)
        order_day = date.today() + timedelta(days=random.choice([0, 0, 1, 2, 3, 5, 7]))
        return {
            "order_id": f"brd_{secrets.token_hex(5)}",
            "order_number": f"DO-{order_day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "brewery_id": brewery.get("brewery_id"),
            "brewery_name": brewery.get("name"),
            "customer_name": customer_name,
            "customer_type": random.choice(self.CUSTOMER_TYPES),
            "customer_contact": self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {random.choice(self.CITIES)}",
            "city": random.choice(self.CITIES),
            "order_date": date.today().isoformat(),
            "requested_delivery_date": order_day.isoformat(),
            "delivery_window": random.choice(["08:00-12:00", "12:00-16:00", "16:00-20:00", "ASAP"]),
            "kegs_count": kegs,
            "keg_size_liters": random.choice(self.KEG_SIZES),
            "keg_style": random.choice(self.BEER_STYLES),
            "keg_unit_price": keg_price,
            "keg_total": keg_total,
            "cases_count": cases,
            "case_format": random.choice(["24x330ml", "24x440ml", "12x500ml", "12x330ml"]),
            "case_unit_price": case_price,
            "case_total": case_total,
            "subtotal": subtotal,
            "discount": discount,
            "delivery_fee": delivery_fee,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Bank Transfer", "Credit Card", "Cash on Delivery", "Cheque", "Net 30"]),
            "payment_status": random.choice(["paid", "paid", "pending", "invoiced", "overdue"]),
            "payment_terms": random.choice(["Due on receipt", "Net 15", "Net 30", "50% deposit"]),
            "delivery_method": random.choice(["Brewery Van", "Third-party Courier", "Customer Pickup", "Refrigerated Truck"]),
            "driver_name": self._person(),
            "vehicle_plate": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د'])}",
            "keg_deposit_total": round(kegs * 200.0, 2),
            "empty_kegs_to_collect": random.randint(0, kegs),
            "delivery_notes": random.choice(["", "Use loading dock", "Call 30 min before arrival", "Deliver to cold room", "Collect empty kegs"]),
            "signed_proof": random.choice([True, True, False]) if order_day <= date.today() else False,
            "status": status or random.choice(["draft", "confirmed", "confirmed", "scheduled", "picked", "in_transit", "delivered", "delivered", "completed", "cancelled"]),
            "notes": random.choice(["", "Priority customer", "Add 2 extra kegs if available", "Return old kegs", "Invoice with delivery"]),
        }

    @keyword("Generate Taproom Order")
    def generate_taproom_order(self, brewery=None, items_count=None, status=None):
        """Generates a taproom order with drinks, food, tab, VAT, tip, payment and status.

        Arguments:
        - ``brewery`` (default ``None``): Optional brewery value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``taproom_order_id``, ``order_number``, ``brewery_id``, ``brewery_name``, ``table_number``, ``area``, ``server_name``, ``customer_name``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``vat``, ``tip``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``opened_at``, ``closed_at``, ``guest_count``, ``split_bill``, ``loyalty_member``, ``promo_applied``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Taproom Order |
        """
        brewery = brewery or self.generate_brewery()
        count = int(items_count) if items_count is not None else random.randint(1, 6)
        items=[]
        for _ in range(count):
            style = random.choice(self.BEER_STYLES)
            qty = random.randint(1, 3)
            price = round(random.uniform(25, 65), 2)
            items.append({"item_type": "Beer", "item_name": random.choice(self.BEER_NAMES), "style": style, "volume_ml": random.choice([250, 330, 400, 500]), "quantity": qty, "unit_price": price, "line_total": round(qty * price, 2)})
        if random.choice([True, False]):
            price = round(random.uniform(15, 65), 2)
            qty = random.randint(1, 3)
            items.append({"item_type": "Food", "item_name": random.choice(["Burger", "Loaded Fries", "Pretzel", "Chicken Wings", "Caesar Salad", "Cheesecake"]), "quantity": qty, "unit_price": price, "line_total": round(qty * price, 2)})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        tip = round(subtotal * random.choice([0.0, 0.05, 0.1, 0.15]) if random.random() < 0.3 else 0.0, 2)
        total = round(subtotal - discount + vat + tip, 2)
        opened = self._now() - timedelta(minutes=random.randint(5, 240))
        return {
            "taproom_order_id": f"brtp_{secrets.token_hex(5)}",
            "order_number": f"TP-{opened.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "brewery_id": brewery.get("brewery_id"),
            "brewery_name": brewery.get("name"),
            "table_number": random.randint(1, 60),
            "area": random.choice(["Indoor", "Outdoor Terrace", "Bar", "Upstairs", "Event Room"]),
            "server_name": self._person(),
            "customer_name": self._person(),
            "items": items,
            "items_count": len(items),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "tip": tip,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Tab"]),
            "payment_status": random.choice(["paid", "paid", "open_tab", "pending"]),
            "opened_at": self._iso(opened),
            "closed_at": self._iso(opened + timedelta(minutes=random.randint(20, 120))) if random.choice([True, False]) else None,
            "guest_count": random.randint(1, 8),
            "split_bill": random.choice([False, False, False, True]),
            "loyalty_member": random.choice([False, False, True]),
            "promo_applied": random.choice([None, None, None, "HAPPY_HOUR", "LUNCH10"]),
            "status": status or random.choice(["open", "open", "served", "paid", "paid", "completed", "void"]),
            "notes": random.choice(["", "Birthday celebration", "No ice", "Allergy: gluten", "Wants flight tasting", "Reserved table"]),
        }

    @keyword("Generate Brewery Tour")
    def generate_brewery_tour(self, brewery=None, days_from_now=None, status=None):
        """Generates a brewery tour booking/slot with capacity, guide, inclusions, price and status.

        Arguments:
        - ``brewery`` (default ``None``): Optional brewery value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tour_id``, ``tour_code``, ``brewery_id``, ``brewery_name``, ``tour_date``, ``start_time``, ``duration_minutes``, ``guide_name``, ``tour_language``, ``capacity``, ``booked_guests``, ``available_spots``, ``price_per_person``, ``currency``, ``includes_tasting``, ``tasting_samples_count``, ``includes_souvenir_glass``, ``includes_snack``, ``age_restricted``, ``booked_by``, ``contact_name``, ``contact_phone``, ``payment_status``, ``meeting_point``, ``safety_gear_required``, ``photos_allowed``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Brewery Tour |
        """
        brewery = brewery or self.generate_brewery()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        capacity = random.randint(8, 40)
        booked = random.randint(0, capacity)
        price = round(random.uniform(75, 260), 2)
        return {
            "tour_id": f"brt_{secrets.token_hex(4)}",
            "tour_code": f"TOUR-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "brewery_id": brewery.get("brewery_id"),
            "brewery_name": brewery.get("name"),
            "tour_date": day.isoformat(),
            "start_time": random.choice(["10:00", "11:00", "12:00", "14:00", "15:00", "16:00", "17:00", "18:00"]),
            "duration_minutes": random.choice([30, 45, 60, 75, 90, 120]),
            "guide_name": self._person(),
            "tour_language": random.choice(["English", "Arabic", "Bilingual"]),
            "capacity": capacity,
            "booked_guests": booked,
            "available_spots": capacity - booked,
            "price_per_person": price,
            "currency": "SAR",
            "includes_tasting": random.choice([True, True, True, False]),
            "tasting_samples_count": random.choice([3, 4, 5, 6]),
            "includes_souvenir_glass": random.choice([True, False]),
            "includes_snack": random.choice([False, False, True]),
            "age_restricted": random.choice([True, True, False]),
            "booked_by": random.choice(["Website", "Walk-in", "Phone", "Hotel Concierge", "Event Group", "Tour Agency"]),
            "contact_name": self._person(),
            "contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "payment_status": random.choice(["paid", "paid", "pending", "deposit_paid"]),
            "meeting_point": random.choice(["Taproom Entrance", "Gift Shop Counter", "Brewery Reception", "Front Patio"]),
            "safety_gear_required": random.choice([False, True]),
            "photos_allowed": random.choice([True, True, False]),
            "status": status or ("completed" if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "open", "full", "completed", "cancelled", "no_show"])),
            "notes": random.choice(["", "Group birthday", "Corporate team event", "Wheelchair access requested", "Tasting only preferred", "Booked by hotel"]),
        }
