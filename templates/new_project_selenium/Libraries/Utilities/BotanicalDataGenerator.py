import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BotanicalDataGenerator:
    """
    Robot Framework library for botanical-garden/herbarium test data: plant
    specimens, botanical gardens, greenhouses, seed bank accessions, herbarium
    records, conservation assessments and guided tours.

    Examples:
    | ${specimen}= | Generate Plant Specimen | family="Arecaceae" |
    | ${garden}= | Generate Botanical Garden |
    | ${seed}= | Generate Seed Bank Accession | specimen=${specimen} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FAMILIES = ["Arecaceae", "Poaceae", "Fabaceae", "Cactaceae", "Lamiaceae", "Asteraceae", "Rosaceae", "Solanaceae", "Euphorbiaceae", "Apocynaceae", "Asparagaceae", "Moraceae", "Zygophyllaceae", "Rhamnaceae"]
    HABITS = ["Tree", "Shrub", "Herb", "Succulent", "Climber", "Grass", "Palm", "Fern", "Epiphyte", "Parasitic"]
    CONSERVATION_STATUSES = ["Least Concern", "Near Threatened", "Vulnerable", "Endangered", "Critically Endangered", "Extinct in the Wild", "Data Deficient"]
    HABITATS = ["Desert", "Wadi", "Mountain", "Coastal", "Oasis", "Gravel Plain", "Rocky Slope", "Saline Flat", "Mangrove", "Forest", "Riparian"]
    GARDEN_ZONES = ["Desert Garden", "Palm Grove", "Shade House", "Rock Garden", "Water Garden", "Children's Garden", "Native Flora Trail", "Succulent House", "Tropical Conservatory", "Herb Garden", "Butterfly Garden"]
    SEED_STORAGE = ["Dry Room", "Cold Room 4C", "Freezer -20C", "Liquid Nitrogen", "Ambient Shelf"]
    PROPAGATION_METHODS = ["Seed", "Cutting", "Tissue Culture", "Division", "Grafting", "Air Layering", "Bulb", "Spore"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Abha", "Tabuk", "AlUla", "Medina", "Jazan"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    PLANTS = [
        ("Date Palm", "Phoenix dactylifera", "Arecaceae", "Palm"), ("Sidr", "Ziziphus spina-christi", "Rhamnaceae", "Tree"),
        ("Ghaf", "Prosopis cineraria", "Fabaceae", "Tree"), ("Arak", "Salvadora persica", "Salvadoraceae", "Shrub"),
        ("Desert Rose", "Adenium obesum", "Apocynaceae", "Succulent"), ("Aloe Vera", "Aloe barbadensis", "Asphodelaceae", "Succulent"),
        ("Tamarisk", "Tamarix aphylla", "Tamaricaceae", "Tree"), ("Juniper", "Juniperus procera", "Cupressaceae", "Tree"),
        ("Lavender", "Lavandula dentata", "Lamiaceae", "Herb"), ("Oleander", "Nerium oleander", "Apocynaceae", "Shrub"),
        ("Pomegranate", "Punica granatum", "Lythraceae", "Shrub"), ("Fig", "Ficus carica", "Moraceae", "Tree"),
        ("Sisal", "Agave sisalana", "Asparagaceae", "Succulent"), ("Desert Truffle", "Terfezia boudieri", "Pezizaceae", "Fungus"),
        ("Wild Rose", "Rosa arabica", "Rosaceae", "Shrub"), ("Moringa", "Moringa peregrina", "Moringaceae", "Tree"),
    ]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BotanicalDataGenerator.FIRST_NAMES)} {random.choice(BotanicalDataGenerator.LAST_NAMES)}"

    @keyword("Get Botanical Families")
    def get_botanical_families(self):
        """Returns supported plant botanical families.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Botanical Families |
        """
        return list(self.FAMILIES)

    @keyword("Get Conservation Statuses")
    def get_conservation_statuses(self):
        """Returns supported IUCN-style conservation statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Conservation Statuses |
        """
        return list(self.CONSERVATION_STATUSES)

    @keyword("Generate Botanical Garden")
    def generate_botanical_garden(self, name=None, city=None, area_hectares=None, status=None):
        """Generates a botanical garden with zones, collections, staff, visitors and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``area_hectares`` (default ``None``): Optional area hectares value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``garden_id``, ``garden_code``, ``name``, ``city``, ``region``, ``address``, ``area_hectares``, ``opened_year``, ``owner``, ``director``, ``zones``, ``zones_count``, ``plant_species_count``, ``native_species_count``, ``endangered_species_count``, ``greenhouses_count``, ``herbarium_specimens``, ``seed_bank_accessions``, ``nursery``, ``research_labs``, ``library``, ``visitor_center``, ``cafe``, ``gift_shop``, ``wheelchair_accessible``, ``guided_tours_daily``, ``staff_count``, ``volunteers_count``, ``annual_visitors``, ``ticket_price_adult``, ``ticket_price_child``, ``currency``, ``opening_time``, ``closing_time``, ``rating``, ``status``.

        Example:
        | ${result}= | Generate Botanical Garden |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{city} {random.choice(['Royal', 'National', 'Desert', 'Oasis', 'Heritage', 'Future', 'Green'])} Botanical Garden"
        area = round(float(area_hectares), 2) if area_hectares is not None else round(random.uniform(2, 250), 2)
        return {
            "garden_id": f"bg_{secrets.token_hex(4)}",
            "garden_code": f"BG-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "city": city,
            "region": random.choice(["Riyadh", "Makkah", "Eastern Province", "Asir", "Tabuk", "Madinah", "Jazan"]),
            "address": f"{city} - {random.choice(['King Fahd Road', 'University Road', 'Park Entrance', 'Heritage District'])}",
            "area_hectares": area,
            "opened_year": random.randint(1980, 2024),
            "owner": random.choice(["Ministry of Environment", "Municipality", "University", "Botanical Society", "Private Foundation", "Royal Commission"]),
            "director": self._person(),
            "zones": random.sample(self.GARDEN_ZONES, k=random.randint(3, 8)),
            "zones_count": random.randint(3, 12),
            "plant_species_count": random.randint(150, 5000),
            "native_species_count": random.randint(50, 1500),
            "endangered_species_count": random.randint(5, 200),
            "greenhouses_count": random.randint(0, 6),
            "herbarium_specimens": random.randint(0, 50000),
            "seed_bank_accessions": random.randint(0, 12000),
            "nursery": random.choice([True, True, False]),
            "research_labs": random.choice([True, False]),
            "library": random.choice([True, False]),
            "visitor_center": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "gift_shop": random.choice([True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "guided_tours_daily": random.randint(0, 6),
            "staff_count": random.randint(8, 200),
            "volunteers_count": random.randint(0, 150),
            "annual_visitors": random.randint(5000, 800000),
            "ticket_price_adult": round(random.uniform(0, 50), 2),
            "ticket_price_child": round(random.uniform(0, 25), 2),
            "currency": "SAR",
            "opening_time": random.choice(["07:00", "08:00", "09:00"]),
            "closing_time": random.choice(["17:00", "18:00", "20:00", "22:00"]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "status": status or random.choice(["open", "open", "open", "seasonal", "renovation", "closed"]),
        }

    @keyword("Generate Plant Specimen")
    def generate_plant_specimen(self, scientific_name=None, local_name=None, family=None, habit=None, status=None):
        """Generates a plant specimen with taxonomy, origin, habitat, description and care needs.

        Arguments:
        - ``scientific_name`` (default ``None``): Optional scientific name override; a realistic value is chosen when omitted.
        - ``local_name`` (default ``None``): Optional local name override; a realistic value is chosen when omitted.
        - ``family`` (default ``None``): Optional family value; the default or a generated value is used when omitted.
        - ``habit`` (default ``None``): Optional habit value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``specimen_id``, ``specimen_code``, ``common_name``, ``scientific_name``, ``family``, ``genus``, ``species``, ``local_name_ar``, ``habit``, ``life_cycle``, ``height_m``, ``spread_m``, ``leaf_type``, ``flower_color``, ``flowering_months``, ``fruit_type``, ``edible``, ``medicinal``, ``fragrant``, ``origin``, ``habitat``, ``altitude_range_m``, ``rainfall_mm``, ``drought_tolerant``, ``salt_tolerant``, ``sun_requirement``, ``water_requirement``, ``soil_type``, ``conservation_status``, ``protected_species``, ``uses``, ``propagation``, ``description``, ``status``.

        Example:
        | ${result}= | Generate Plant Specimen |
        """
        if scientific_name:
            found = next((p for p in self.PLANTS if scientific_name.lower() in p[1].lower() or scientific_name.lower() in p[0].lower()), None)
            common, scientific, fam, plant_habit = found or (local_name or scientific_name, scientific_name, family or random.choice(self.FAMILIES), habit or random.choice(self.HABITS))
        elif family:
            pool = [p for p in self.PLANTS if p[2].lower() == str(family).lower()] or self.PLANTS
            common, scientific, fam, plant_habit = random.choice(pool)
        else:
            common, scientific, fam, plant_habit = random.choice(self.PLANTS)
        if habit:
            plant_habit = habit
        return {
            "specimen_id": f"spc_{secrets.token_hex(4)}",
            "specimen_code": f"PS-{random.randint(100000, 999999)}",
            "common_name": common,
            "scientific_name": scientific,
            "family": fam,
            "genus": scientific.split()[0],
            "species": scientific.split()[1] if len(scientific.split()) > 1 else scientific,
            "local_name_ar": random.choice(["نخلة", "سدر", "غاف", "أراك", "ورد الصحراء", "صبار", "أثل", "عرعر", "لافندر", "دفلة", "رمان", "تين", "أغاف"]),
            "habit": plant_habit,
            "life_cycle": random.choice(["Perennial", "Annual", "Biennial"]),
            "height_m": round(random.uniform(0.2, 20), 2),
            "spread_m": round(random.uniform(0.2, 6), 2),
            "leaf_type": random.choice(["Simple", "Compound", "Needle", "Scale", "Succulent", "Palmate"]),
            "flower_color": random.choice(["White", "Yellow", "Pink", "Purple", "Red", "Orange", "None"]),
            "flowering_months": random.sample(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], k=random.randint(1, 4)),
            "fruit_type": random.choice(["Berry", "Drupe", "Capsule", "Pod", "Nut", "Date", "None"]),
            "edible": random.choice([True, False]),
            "medicinal": random.choice([True, True, False]),
            "fragrant": random.choice([True, False]),
            "origin": random.choice(["Native", "Native", "Native", "Introduced", "Naturalized", "Endemic"]),
            "habitat": random.choice(self.HABITATS),
            "altitude_range_m": f"{random.randint(0, 800)}-{random.randint(900, 2800)}",
            "rainfall_mm": f"{random.randint(20, 250)}-{random.randint(300, 800)}",
            "drought_tolerant": random.choice([True, True, True, False]),
            "salt_tolerant": random.choice([True, False]),
            "sun_requirement": random.choice(["Full Sun", "Partial Shade", "Shade", "Full Sun to Partial Shade"]),
            "water_requirement": random.choice(["Very Low", "Low", "Moderate", "High"]),
            "soil_type": random.choice(["Sandy", "Loamy", "Clay", "Rocky", "Saline", "Well-drained"]),
            "conservation_status": random.choice(self.CONSERVATION_STATUSES),
            "protected_species": random.choice([True, False]),
            "uses": random.sample(["Ornamental", "Shade", "Fruit", "Forage", "Timber", "Medicinal", "Erosion control", "Windbreak", "Fragrance", "Craft"], k=random.randint(1, 3)),
            "propagation": random.sample(self.PROPAGATION_METHODS, k=random.randint(1, 3)),
            "description": f"{common} ({scientific}) is a {plant_habit.lower()} of the {fam} family found in {random.choice(self.HABITATS).lower()} habitats.",
            "status": status or random.choice(["in_collection", "in_collection", "in_collection", "rare", "seed_banked", "propagated", "archived"]),
        }

    @keyword("Generate Herbarium Record")
    def generate_herbarium_record(self, specimen=None, accession_date=None, collector_name=None, status=None):
        """Generates an herbarium sheet record with collection locality, accession and identification.

        Arguments:
        - ``specimen`` (default ``None``): Optional specimen value; the default or a generated value is used when omitted.
        - ``accession_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``collector_name`` (default ``None``): Optional collector name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``herbarium_id``, ``barcode``, ``specimen_id``, ``scientific_name``, ``common_name``, ``family``, ``collector_name``, ``collector_number``, ``collection_date``, ``accession_date``, ``country``, ``region``, ``locality``, ``latitude``, ``longitude``, ``altitude_m``, ``habitat``, ``identified_by``, ``identified_date``, ``identification_confidence``, ``sheet_count``, ``duplicates_sent_to``, ``phenology``, ``preservation_method``, ``dna_sample_available``, ``photos_count``, ``condition``, ``storage_location``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Herbarium Record |
        """
        specimen = specimen or self.generate_plant_specimen()
        collected = date.fromisoformat(str(accession_date)[:10]) if accession_date else date.today() - timedelta(days=random.randint(1, 2000))
        lat_base = random.uniform(18.0, 30.0)
        lon_base = random.uniform(36.0, 49.0)
        return {
            "herbarium_id": f"hrb_{secrets.token_hex(4)}",
            "barcode": f"HB-{random.randint(1000000, 9999999)}",
            "specimen_id": specimen.get("specimen_id"),
            "scientific_name": specimen.get("scientific_name"),
            "common_name": specimen.get("common_name"),
            "family": specimen.get("family"),
            "collector_name": collector_name or self._person(),
            "collector_number": f"C-{random.randint(1000, 9999)}",
            "collection_date": collected.isoformat(),
            "accession_date": (collected + timedelta(days=random.randint(1, 30))).isoformat(),
            "country": random.choice(["Saudi Arabia", "Saudi Arabia", "Saudi Arabia", "UAE", "Jordan", "Egypt", "Yemen"]),
            "region": random.choice(["Riyadh", "Makkah", "Madinah", "Asir", "Tabuk", "Hail", "Jazan", "Eastern Province"]),
            "locality": random.choice(["Wadi Hanifa", "Tuwaiq Escarpment", "Asir Highlands", "AlUla Oasis", "Empty Quarter Edge", "Farasan Islands", "Tabuk Mountains", "Hail Desert"]),
            "latitude": round(lat_base, 5),
            "longitude": round(lon_base, 5),
            "altitude_m": random.randint(10, 2800),
            "habitat": specimen.get("habitat", random.choice(self.HABITATS)),
            "identified_by": self._person(),
            "identified_date": (collected + timedelta(days=random.randint(1, 60))).isoformat(),
            "identification_confidence": random.choice(["High", "High", "Medium", "Low"]),
            "sheet_count": random.randint(1, 4),
            "duplicates_sent_to": random.sample(["Riyadh Herbarium", "Kew Gardens", "Edinburgh", "Cairo University", "Local University Herbarium"], k=random.randint(0, 2)),
            "phenology": random.sample(["Flowering", "Fruiting", "Vegetative", "Seed", "Dormant"], k=random.randint(1, 2)),
            "preservation_method": random.choice(["Pressed and dried", "Spirit collection", "Carpological material", "Wood sample", "DNA voucher"]),
            "dna_sample_available": random.choice([True, False]),
            "photos_count": random.randint(1, 10),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Fair", "Needs mounting"]),
            "storage_location": f"Cabinet {random.choice(['A', 'B', 'C', 'D'])}{random.randint(1, 20)}-Drawer {random.randint(1, 12)}",
            "notes": random.choice(["", "Type specimen", "Rare collection", "Needs re-identification", "Collected with permit", "Duplicate exchanged"]),
            "status": status or random.choice(["accessioned", "accessioned", "mounted", "digitized", "on_loan", "missing"]),
        }

    @keyword("Generate Greenhouse")
    def generate_greenhouse(self, name=None, greenhouse_type=None, area_sqm=None, zone=None, status=None):
        """Generates a greenhouse with size, climate, irrigation, controls and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``greenhouse_type`` (default ``None``): Optional greenhouse type override; a realistic value is chosen when omitted.
        - ``area_sqm`` (default ``None``): Optional area in square metres.
        - ``zone`` (default ``None``): Optional desk zone override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``greenhouse_id``, ``greenhouse_code``, ``name``, ``greenhouse_type``, ``zone``, ``area_sqm``, ``glass_panels_count``, ``roof_vent_count``, ``heating_system``, ``cooling_system``, ``temperature_c``, ``target_temperature_min_c``, ``target_temperature_max_c``, ``humidity_percent``, ``light_level_lux``, ``lighting``, ``irrigation_system``, ``climate_controller``, ``automatic_controls``, ``sensor_count``, ``co2_enrichment``, ``soil_or_hydroponic``, ``plant_capacity``, ``special_collections``, ``accession_areas``, ``visitor_accessible``, ``last_maintenance_date``, ``energy_usage_kwh_day``, ``water_usage_liters_day``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Greenhouse |
        """
        greenhouse_type = greenhouse_type or random.choice(["Tropical House", "Desert House", "Orchid House", "Fern House", "Cactus House", "Seedling Nursery", "Research Greenhouse", "Water Lily House", "Cold House"])
        area = float(area_sqm) if area_sqm is not None else round(random.uniform(50, 3000), 1)
        return {
            "greenhouse_id": f"gh_{secrets.token_hex(4)}",
            "greenhouse_code": f"GH-{random.randint(100, 999)}",
            "name": name or f"{greenhouse_type} {random.randint(1, 9)}",
            "greenhouse_type": greenhouse_type,
            "zone": zone or random.choice(self.GARDEN_ZONES),
            "area_sqm": area,
            "glass_panels_count": int(area * random.uniform(0.8, 1.5)),
            "roof_vent_count": random.randint(0, 20),
            "heating_system": random.choice(["Gas", "Electric", "Heat pump", "Solar", "None"]),
            "cooling_system": random.choice(["Evaporative pad", "Fogging", "Shade net", "Chiller", "Passive vents"]),
            "temperature_c": round(random.uniform(18, 32), 1),
            "target_temperature_min_c": round(random.uniform(14, 20), 1),
            "target_temperature_max_c": round(random.uniform(28, 34), 1),
            "humidity_percent": round(random.uniform(45, 90), 1),
            "light_level_lux": random.randint(5000, 50000),
            "lighting": random.choice(["Natural", "LED grow lights", "Supplemental HID", "Shade mesh", "Automated blinds"]),
            "irrigation_system": random.choice(["Drip", "Misting", "Sprinkler", "Flood bench", "Ebb and flow", "Manual"]),
            "climate_controller": random.choice(["Priva", "HortiMaX", "Autogrow", "Siemens BMS", "Local controller"]),
            "automatic_controls": random.choice(["Fully automated", "Semi-automated", "Manual"]),
            "sensor_count": random.randint(2, 30),
            "co2_enrichment": random.choice([True, False]),
            "soil_or_hydroponic": random.choice(["Soil beds", "Benches", "Hydroponics", "Rockwool", "Gravel bed"]),
            "plant_capacity": int(area * random.uniform(0.5, 4.0)),
            "special_collections": random.sample(["Orchids", "Ferns", "Cacti", "Succulents", "Water lilies", "Carnivorous plants", "Seedlings", "Hanging plants"], k=random.randint(1, 3)),
            "accession_areas": random.choice([True, False]),
            "visitor_accessible": random.choice([True, True, False]),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 60))).isoformat(),
            "energy_usage_kwh_day": round(random.uniform(5, 800), 1),
            "water_usage_liters_day": round(random.uniform(20, 2500), 1),
            "status": status or random.choice(["operational", "operational", "operational", "maintenance", "ventilation_issue", "closed"]),
            "notes": random.choice(["", "High temperature alarm", "New misting system", "Scheduled glass cleaning", "Rare orchid display"]),
        }

    @keyword("Generate Seed Bank Accession")
    def generate_seed_bank_accession(self, specimen=None, quantity_seeds=None, storage_type=None, status=None):
        """Generates a seed bank accession with collection details, moisture, viability and storage.

        Arguments:
        - ``specimen`` (default ``None``): Optional specimen value; the default or a generated value is used when omitted.
        - ``quantity_seeds`` (default ``None``): Optional quantity seeds value; the default or a generated value is used when omitted.
        - ``storage_type`` (default ``None``): Optional storage type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``accession_id``, ``accession_number``, ``specimen_id``, ``scientific_name``, ``family``, ``collection_date``, ``collector_name``, ``locality``, ``region``, ``habitat``, ``collection_method``, ``quantity_seeds``, ``quantity_grams``, ``duplicates_shared``, ``storage_type``, ``storage_temperature_c``, ``relative_humidity_percent``, ``moisture_content_percent``, ``initial_viability_percent``, ``current_viability_percent``, ``germination_tested``, ``last_test_date``, ``next_test_date``, ``dormancy``, ``pretreatment``, ``storage_location``, ``duplicate_set``, ``protected_species``, ``conservation_status``, ``reintroduction_priority``, ``conditions_of_use``, ``status``, ``notes``, ``Dry Room``, ``Cold Room 4C``, ``Freezer -20C``, ``Liquid Nitrogen``, ``Ambient Shelf``.

        Example:
        | ${result}= | Generate Seed Bank Accession |
        """
        specimen = specimen or self.generate_plant_specimen()
        quantity = int(quantity_seeds) if quantity_seeds is not None else random.choice([50, 100, 250, 500, 1000, 5000, 10000])
        storage = storage_type or random.choice(self.SEED_STORAGE)
        collected = date.today() - timedelta(days=random.randint(30, 2000))
        viability = round(random.uniform(55, 98), 1)
        return {
            "accession_id": f"seed_{secrets.token_hex(4)}",
            "accession_number": f"SB-{collected.year}-{random.randint(10000, 99999)}",
            "specimen_id": specimen.get("specimen_id"),
            "scientific_name": specimen.get("scientific_name"),
            "family": specimen.get("family"),
            "collection_date": collected.isoformat(),
            "collector_name": self._person(),
            "locality": random.choice(["Wadi Hanifa", "Tuwaiq Escarpment", "Asir Highlands", "AlUla Oasis", "Tabuk Mountains", "Hail Desert", "Farasan Islands"]),
            "region": random.choice(["Riyadh", "Makkah", "Asir", "Tabuk", "Hail", "Jazan", "Madinah"]),
            "habitat": specimen.get("habitat", random.choice(self.HABITATS)),
            "collection_method": random.choice(["Hand collection", "Seed traps", "Shaking branches", "Fruit collection", "Beating trays"]),
            "quantity_seeds": quantity,
            "quantity_grams": round(quantity * random.uniform(0.002, 0.15), 2),
            "duplicates_shared": random.randint(0, 20),
            "storage_type": storage,
            "storage_temperature_c": {"Dry Room": random.randint(15, 22), "Cold Room 4C": 4, "Freezer -20C": -20, "Liquid Nitrogen": -196, "Ambient Shelf": random.randint(20, 28)}.get(storage, 15),
            "relative_humidity_percent": random.randint(5, 35),
            "moisture_content_percent": round(random.uniform(3.0, 12.0), 1),
            "initial_viability_percent": viability,
            "current_viability_percent": round(viability * random.uniform(0.85, 1.0), 1),
            "germination_tested": random.choice([True, True, False]),
            "last_test_date": (date.today() - timedelta(days=random.randint(30, 730))).isoformat(),
            "next_test_date": (date.today() + timedelta(days=random.randint(30, 900))).isoformat(),
            "dormancy": random.choice(["None", "Physical", "Physiological", "Morphological", "Combined"]),
            "pretreatment": random.choice(["None", "Scarification", "Cold stratification", "Soaking", "Gibberellic acid", "Smoke treatment"]),
            "storage_location": f"Vault {random.choice(['A', 'B', 'C'])}-Shelf {random.randint(1, 20)}-Box {random.randint(1, 50):02d}",
            "duplicate_set": random.choice([True, False]),
            "protected_species": bool(specimen.get("protected_species", False)),
            "conservation_status": specimen.get("conservation_status", random.choice(self.CONSERVATION_STATUSES)),
            "reintroduction_priority": random.choice(["High", "Medium", "Low", "None"]),
            "conditions_of_use": random.choice(["Research only", "Conservation only", "Research and restoration", "Restricted"]),
            "status": status or random.choice(["available", "available", "available", "low_stock", "quarantined", "testing", "depleted", "expired"]),
            "notes": random.choice(["", "Good germination response", "Needs viability retest", "Collected under permit", "Duplicate to Kew"]),
        }

    @keyword("Generate Conservation Assessment")
    def generate_conservation_assessment(self, specimen=None, assessor_name=None, assessment_date=None, threat_level=None):
        """Generates a plant conservation assessment with population, threats, status and actions.

        Arguments:
        - ``specimen`` (default ``None``): Optional specimen value; the default or a generated value is used when omitted.
        - ``assessor_name`` (default ``None``): Optional assessor name override; a realistic value is chosen when omitted.
        - ``assessment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``threat_level`` (default ``None``): Optional threat level value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_number``, ``specimen_id``, ``scientific_name``, ``common_name``, ``family``, ``assessment_date``, ``assessor_name``, ``assessment_scope``, ``conservation_status``, ``previous_status``, ``population_estimate``, ``population_trend``, ``generations_observed``, ``extent_of_occurrence_km2``, ``area_of_occupancy_km2``, ``locations_count``, ``severe_fragmentation``, ``threats``, ``threat_level``, ``habitat_quality``, ``protected_areas_covered_percent``, ``ex_situ_collections``, ``seed_bank_accessions``, ``conservation_actions``, ``action_priority``, ``next_review_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Conservation Assessment |
        """
        specimen = specimen or self.generate_plant_specimen()
        day = date.fromisoformat(str(assessment_date)[:10]) if assessment_date else date.today() - timedelta(days=random.randint(0, 180))
        status_value = random.choice(self.CONSERVATION_STATUSES)
        if status_value == "Least Concern" and random.random() < 0.5:
            status_value = random.choice(["Near Threatened", "Vulnerable", "Endangered"])
        return {
            "assessment_id": f"cas_{secrets.token_hex(4)}",
            "assessment_number": f"CA-{day.year}-{random.randint(1000, 9999)}",
            "specimen_id": specimen.get("specimen_id"),
            "scientific_name": specimen.get("scientific_name"),
            "common_name": specimen.get("common_name"),
            "family": specimen.get("family"),
            "assessment_date": day.isoformat(),
            "assessor_name": assessor_name or self._person(),
            "assessment_scope": random.choice(["Global", "Regional", "National", "Local", "Site-specific"]),
            "conservation_status": status_value,
            "previous_status": random.choice(self.CONSERVATION_STATUSES),
            "population_estimate": random.randint(20, 500000),
            "population_trend": random.choice(["increasing", "stable", "decreasing", "unknown"]),
            "generations_observed": random.randint(1, 12),
            "extent_of_occurrence_km2": random.randint(50, 500000),
            "area_of_occupancy_km2": random.randint(1, 50000),
            "locations_count": random.randint(1, 50),
            "severe_fragmentation": random.choice([True, False]),
            "threats": random.sample(["Urban development", "Overgrazing", "Climate change", "Drought", "Land conversion", "Invasive species", "Fire", "Mining", "Off-road driving", "Illegal collection", "Pests", "Disease"], k=random.randint(1, 5)),
            "threat_level": threat_level or random.choice(["low", "low", "moderate", "high", "critical"]),
            "habitat_quality": random.choice(["excellent", "good", "fair", "poor", "degraded"]),
            "protected_areas_covered_percent": random.randint(0, 100),
            "ex_situ_collections": random.choice([True, False]),
            "seed_bank_accessions": random.randint(0, 20),
            "conservation_actions": random.sample(["Habitat protection", "Seed banking", "Propagation and reintroduction", "Community awareness", "Monitoring program", "Ex-situ living collection", "Legal protection", "Research"], k=random.randint(1, 4)),
            "action_priority": random.choice(["low", "medium", "high", "urgent"]),
            "next_review_date": (day + timedelta(days=random.choice([365, 730, 1095]))).isoformat(),
            "status": random.choice(["draft", "submitted", "reviewed", "published", "approved", "needs_update"]),
            "notes": random.choice(["", "Population declining near urban area", "Stable in protected wadi", "Needs field survey update", "Priority for seed collection"]),
        }

    @keyword("Generate Propagation Batch")
    def generate_propagation_batch(self, specimen=None, method=None, quantity=None, started_days_ago=None, status=None):
        """Generates a plant propagation batch with method, quantity, germination, survival and location.

        Arguments:
        - ``specimen`` (default ``None``): Optional specimen value; the default or a generated value is used when omitted.
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``started_days_ago`` (default ``None``): Optional day offset/value for started days ago; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_number``, ``specimen_id``, ``scientific_name``, ``family``, ``method``, ``quantity_started``, ``start_date``, ``age_days``, ``propagation_location``, ``substrate``, ``container``, ``hormone_treatment``, ``germination_percent``, ``roots_formed_percent``, ``germinated_count``, ``rooted_count``, ``survived_count``, ``survival_percent``, ``ready_for_transplant``, ``transplant_date``, ``watering``, ``fertilizer``, ``pests_detected``, ``discarded_count``, ``purpose``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Propagation Batch |
        """
        specimen = specimen or self.generate_plant_specimen()
        method = method or random.choice(specimen.get("propagation", self.PROPAGATION_METHODS))
        qty = int(quantity) if quantity is not None else random.choice([50, 100, 200, 500, 1000, 2500])
        started = date.today() - timedelta(days=int(started_days_ago) if started_days_ago is not None else random.randint(7, 300))
        rate = round(random.uniform(35, 95), 1)
        germinated = int(qty * rate / 100.0)
        survived = int(germinated * random.uniform(0.65, 0.98))
        return {
            "batch_id": f"prop_{secrets.token_hex(4)}",
            "batch_number": f"PB-{started.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "specimen_id": specimen.get("specimen_id"),
            "scientific_name": specimen.get("scientific_name"),
            "family": specimen.get("family"),
            "method": method,
            "quantity_started": qty,
            "start_date": started.isoformat(),
            "age_days": (date.today() - started).days,
            "propagation_location": random.choice(["Nursery Bench 1", "Nursery Bench 2", "Shade House", "Greenhouse 1", "Tissue Culture Lab", "Mist Bench", "Seedling Nursery"]),
            "substrate": random.choice(["Peat/perlite", "Sand", "Coir", "Rockwool", "Local soil mix", "Agar media", "Compost mix"]),
            "container": random.choice(["Seed tray", "Cell plug", "Pot 5cm", "Pot 10cm", "Root trainer", "Culture vessel"]),
            "hormone_treatment": random.choice(["None", "IBA rooting powder", "NAA", "GA3", "Smoke water"]),
            "germination_percent": rate if "Seed" in method else None,
            "roots_formed_percent": rate if "Cutting" in method or "Division" in method else None,
            "germinated_count": germinated if "Seed" in method else None,
            "rooted_count": germinated if "Cutting" in method else None,
            "survived_count": survived,
            "survival_percent": round(survived * 100.0 / max(1, qty), 1),
            "ready_for_transplant": survived > 0 and (date.today() - started).days >= random.choice([30, 60, 90]),
            "transplant_date": (started + timedelta(days=random.choice([45, 60, 90, 120]))).isoformat(),
            "watering": random.choice(["Daily mist", "Every 2 days", "Weekly", "Automated drip"]),
            "fertilizer": random.choice(["None", "Weekly liquid feed", "Slow release", "Monthly feed"]),
            "pests_detected": random.sample(["None", "None", "Aphids", "Whitefly", "Fungus gnats", "Mites", "Mildew"], k=random.randint(1, 2)),
            "discarded_count": max(0, germinated - survived),
            "purpose": random.choice(["Garden collection", "Reintroduction", "Seed production", "Plant sale", "Research", "Exhibition"]),
            "status": status or random.choice(["sown", "germinating", "rooting", "growing", "growing", "ready", "transplanted", "failed"]),
            "notes": random.choice(["", "Good germination", "Move to shade house", "Needs pricking out", "Check fungus gnats", "Ready for garden planting"]),
        }

    @keyword("Generate Garden Guided Tour")
    def generate_garden_guided_tour(self, garden=None, tour_name=None, guide_name=None, days_from_now=None, status=None):
        """Generates a botanical garden guided tour with route, timing, capacity and bookings.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``tour_name`` (default ``None``): Optional tour name override; a realistic value is chosen when omitted.
        - ``guide_name`` (default ``None``): Optional guide name override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tour_id``, ``tour_code``, ``tour_name``, ``garden_id``, ``garden_name``, ``city``, ``tour_date``, ``start_time``, ``duration_minutes``, ``guide_name``, ``guide_languages``, ``language``, ``capacity``, ``booked``, ``spots_available``, ``price_adult``, ``price_child``, ``currency``, ``meeting_point``, ``route``, ``stops_count``, ``highlights``, ``accessibility``, ``family_friendly``, ``weather_dependent``, ``private_group``, ``school_group``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Garden Guided Tour |
        """
        garden = garden or self.generate_botanical_garden()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 3, 5, 7, 14]))
        capacity = random.choice([10, 15, 20, 25, 30, 40])
        booked = random.randint(0, capacity)
        duration = random.choice([45, 60, 75, 90, 120])
        start_hour = random.choice([8, 9, 10, 11, 15, 16, 17])
        language = random.choice(["Arabic", "English", "Arabic & English", "French", "Sign Language"])
        return {
            "tour_id": f"tour_{secrets.token_hex(4)}",
            "tour_code": f"GT-{random.randint(1000, 9999)}",
            "tour_name": tour_name or random.choice(["Highlights Tour", "Desert Plants Tour", "Palm Collection Tour", "Family Discovery Walk", "Photography Tour", "Conservation Tour", "Medicinal Plants Tour", "Sunset Walk"]),
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "city": garden.get("city"),
            "tour_date": day.isoformat(),
            "start_time": f"{start_hour:02d}:00",
            "duration_minutes": duration,
            "guide_name": guide_name or self._person(),
            "guide_languages": random.sample(["Arabic", "English", "French", "Sign Language"], k=random.randint(1, 2)),
            "language": language,
            "capacity": capacity,
            "booked": booked,
            "spots_available": capacity - booked,
            "price_adult": round(random.uniform(0, 80), 2),
            "price_child": round(random.uniform(0, 40), 2),
            "currency": "SAR",
            "meeting_point": random.choice(["Visitor Center", "Main Gate", "Palm Grove Entrance", "Glasshouse Lobby", "Garden Cafe"]),
            "route": random.sample(self.GARDEN_ZONES, k=random.randint(3, 6)),
            "stops_count": random.randint(3, 8),
            "highlights": random.sample(["Ancient Sidr tree", "Rare desert rose collection", "Date palm varieties", "Herb garden fragrance stop", "Butterfly garden", "Seed bank window", "Orchid greenhouse", "Water garden"], k=random.randint(2, 5)),
            "accessibility": random.choice(["Fully accessible", "Partially accessible", "Not wheelchair accessible", "Sensory-friendly"]),
            "family_friendly": random.choice([True, True, False]),
            "weather_dependent": random.choice([True, False]),
            "private_group": random.choice([False, False, True]),
            "school_group": random.choice([False, False, True]),
            "status": status or random.choice(["scheduled", "scheduled", "open", "confirmed", "full", "completed", "completed", "cancelled", "weather_cancelled"]),
            "notes": random.choice(["", "Bring hat and water", "Tour proceeds in light rain", "Meet 10 minutes early", "Photography allowed"]),
        }
