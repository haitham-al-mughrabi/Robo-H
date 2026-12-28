import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BeekeepingDataGenerator:
    """
    Robot Framework library for beekeeping/apiary test data: apiaries, hives,
    inspections, honey harvests, queen records and treatments.

    Examples:
    | ${apiary}= | Generate Apiary | region="Asir" |
    | ${hive}= | Generate Beehive | apiary=${apiary} |
    | ${harvest}= | Generate Honey Harvest | hive=${hive} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    REGIONS = ["Asir", "Jazan", "Al Bahah", "Hail", "Qassim", "Riyadh", "Madinah", "Tabuk"]
    HONEY_TYPES = ["Sidr", "Acacia", "Wildflower", "Clover", "Citrus", "Eucalyptus", "Lavender", "Mountain Honey", "Black Seed"]
    HIVE_TYPES = ["Langstroth", "Dadant", "Top Bar", "Warré", "Horizontal", "Traditional Clay", "Foam Nucleus"]
    BEE_RACES = ["Carniolan", "Italian", "Buckfast", "Caucasian", "Russian", "Local Saudi", "Hybrid"]
    TEMPERAMENTS = ["calm", "calm", "calm", "moderate", "defensive", "aggressive"]
    INSPECTION_PURPOSES = ["Routine Check", "Varroa Count", "Swarm Control", "Queen Check", "Super Check", "Feeding Check", "Harvest Readiness", "Disease Check"]
    TREATMENTS = ["Oxalic Acid", "Formic Acid", "Thymol Gel", "Sugar Syrup Feed", "Pollen Patty", "Antibiotic", "Nosema Treatment"]
    HEALTH_STATUSES = ["healthy", "healthy", "healthy", "needs_attention", "queenless", "diseased", "absconded"]
    DISEASES = ["Varroa", "Nosema", "American Foulbrood", "European Foulbrood", "Sacbrood", "Chalkbrood", "Wax Moth", "None"]
    STATUSES = ["active", "active", "active", "inactive", "sold", "dead", "transferred"]
    CITIES = ["Abha", "Khamis Mushait", "Jazan", "Al Bahah", "Hail", "Buraidah", "Riyadh", "Madinah", "Tabuk"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Honey Types")
    def get_honey_types(self):
        """Returns supported honey varieties.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Honey Types |
        """
        return list(self.HONEY_TYPES)

    @keyword("Get Bee Races")
    def get_bee_races(self):
        """Returns supported honeybee races.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bee Races |
        """
        return list(self.BEE_RACES)

    @keyword("Generate Apiary")
    def generate_apiary(self, name=None, region=None, city=None, owner_name=None, status=None):
        """Generates an apiary site with location, colony count and registration.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``owner_name`` (default ``None``): Optional owner name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``apiary_id``, ``apiary_name``, ``registration_number``, ``owner_name``, ``owner_phone``, ``region``, ``city``, ``latitude``, ``longitude``, ``altitude_m``, ``area_hectares``, ``hive_count``, ``active_colonies``, ``queen_rearing``, ``main_flow_months``, ``flora_sources``, ``status``, ``established_date``, ``certified_organic``, ``created_at``.

        Example:
        | ${result}= | Generate Apiary |
        """
        region = region or random.choice(self.REGIONS)
        city = city or random.choice(self.CITIES)
        hive_count = random.randint(5, 250)
        return {
            "apiary_id": f"api_{secrets.token_hex(4)}",
            "apiary_name": name or f"{region} {random.choice(['Golden', 'Mountain', 'Valley', 'Desert', 'Royal'])} Apiary",
            "registration_number": f"BEE-{random.randint(100000, 999999)}",
            "owner_name": owner_name or f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal', 'Saeed'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Asiri', 'Al-Ghamdi'])}",
            "owner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "region": region,
            "city": city,
            "latitude": round(random.uniform(17.0, 27.0), 5),
            "longitude": round(random.uniform(40.0, 46.0), 5),
            "altitude_m": random.randint(100, 2400),
            "area_hectares": round(random.uniform(0.2, 12.0), 2),
            "hive_count": hive_count,
            "active_colonies": int(hive_count * random.uniform(0.75, 1.0)),
            "queen_rearing": random.choice([True, False]),
            "main_flow_months": random.sample(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], k=random.randint(2, 5)),
            "flora_sources": random.sample(["Sidr", "Acacia", "Citrus", "Lavender", "Clover", "Eucalyptus", "Almond", "Mountain Herbs"], k=random.randint(2, 5)),
            "status": status or random.choice(["active", "active", "active", "pending_license", "inactive"]),
            "established_date": (date.today() - timedelta(days=random.randint(30, 2500))).isoformat(),
            "certified_organic": random.choice([True, False]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Beehive")
    def generate_beehive(self, apiary=None, hive_type=None, bee_race=None, status=None):
        """Generates a beehive record with queen, frames, weight and health data.

        Arguments:
        - ``apiary`` (default ``None``): Optional apiary value; the default or a generated value is used when omitted.
        - ``hive_type`` (default ``None``): Optional hive type override; a realistic value is chosen when omitted.
        - ``bee_race`` (default ``None``): Optional bee race value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``hive_id``, ``hive_number``, ``apiary_id``, ``apiary_name``, ``region``, ``hive_type``, ``bee_race``, ``temperament``, ``installed_date``, ``has_queen``, ``queen_year``, ``queen_marked``, ``queen_color``, ``frames_total``, ``brood_frames``, ``honey_frames``, ``pollen_frames``, ``bee_population_estimate``, ``hive_weight_kg``, ``honey_super_present``, ``varroa_count``, ``varroa_threshold``, ``disease``, ``health_status``, ``status``, ``last_inspection_date``, ``next_inspection_due``, ``treatment_needed``, ``notes``.

        Example:
        | ${result}= | Generate Beehive |
        """
        apiary = apiary or self.generate_apiary()
        hive_type = hive_type or random.choice(self.HIVE_TYPES)
        bee_race = bee_race or random.choice(self.BEE_RACES)
        frames = random.randint(4, 12)
        brood_frames = random.randint(0, max(1, frames - 2))
        honey_frames = random.randint(0, max(0, frames - brood_frames))
        has_queen = random.choice([True, True, True, True, False])
        queen_age = random.randint(0, 3)
        return {
            "hive_id": f"hiv_{secrets.token_hex(4)}",
            "hive_number": f"H-{random.randint(1, 999):03d}",
            "apiary_id": apiary.get("apiary_id"),
            "apiary_name": apiary.get("apiary_name"),
            "region": apiary.get("region"),
            "hive_type": hive_type,
            "bee_race": bee_race,
            "temperament": random.choice(self.TEMPERAMENTS),
            "installed_date": (date.today() - timedelta(days=random.randint(30, 1500))).isoformat(),
            "has_queen": has_queen,
            "queen_year": (date.today().year - queen_age) if has_queen else None,
            "queen_marked": random.choice([True, True, False]) if has_queen else False,
            "queen_color": random.choice(["White", "Yellow", "Red", "Green", "Blue"]) if has_queen else None,
            "frames_total": frames,
            "brood_frames": brood_frames,
            "honey_frames": honey_frames,
            "pollen_frames": max(0, frames - brood_frames - honey_frames),
            "bee_population_estimate": random.randint(2000, 65000) if has_queen else random.randint(500, 8000),
            "hive_weight_kg": round(random.uniform(8, 65), 1),
            "honey_super_present": random.choice([True, True, False]),
            "varroa_count": random.randint(0, 18),
            "varroa_threshold": 3,
            "disease": random.choice(self.DISEASES),
            "health_status": random.choice(self.HEALTH_STATUSES) if has_queen else "queenless",
            "status": status or random.choice(self.STATUSES),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(0, 45))).isoformat(),
            "next_inspection_due": (date.today() + timedelta(days=random.randint(1, 14))).isoformat(),
            "treatment_needed": random.choice([True, False]),
            "notes": random.choice(["", "Strong colony", "Add super soon", "Check for swarm cells", "Queen laying well", "Feed if weight low"]),
        }

    @keyword("Generate Hive Inspection")
    def generate_hive_inspection(self, hive=None, inspector_name=None, purpose=None, days_ago=None):
        """Generates a hive inspection record with observations, scores and actions.

        Arguments:
        - ``hive`` (default ``None``): Optional hive value; the default or a generated value is used when omitted.
        - ``inspector_name`` (default ``None``): Optional inspector name override.
        - ``purpose`` (default ``None``): Optional purpose value; the default or a generated value is used when omitted.
        - ``days_ago`` (default ``None``): Optional days ago value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``hive_id``, ``hive_number``, ``apiary_id``, ``apiary_name``, ``inspected_at``, ``inspection_date``, ``inspector_name``, ``purpose``, ``weather``, ``temperature_c``, ``queen_seen``, ``queen_cells_present``, ``queen_cells_count``, ``eggs_seen``, ``larvae_seen``, ``brood_pattern``, ``temperament_observed``, ``varroa_count``, ``varroa_treatment_needed``, ``stores_honey_frames``, ``stores_pollen_frames``, ``pests_seen``, ``disease_suspected``, ``action_taken``, ``hive_score``, ``next_inspection_date``, ``notes``.

        Example:
        | ${result}= | Generate Hive Inspection |
        """
        hive = hive or self.generate_beehive()
        purpose = purpose or random.choice(self.INSPECTION_PURPOSES)
        inspected = date.today() - timedelta(days=int(days_ago) if days_ago is not None else random.randint(0, 30))
        queen_seen = bool(hive.get("has_queen", True)) and random.choice([True, True, True, False])
        eggs_seen = queen_seen and random.choice([True, True, False])
        queen_cells = random.choice([0, 0, 0, 1, 3, 8])
        varroa = random.randint(0, 20)
        return {
            "inspection_id": f"ins_{secrets.token_hex(4)}",
            "hive_id": hive.get("hive_id"),
            "hive_number": hive.get("hive_number"),
            "apiary_id": hive.get("apiary_id"),
            "apiary_name": hive.get("apiary_name"),
            "inspected_at": self._iso(self._now() - timedelta(days=(date.today() - inspected).days)),
            "inspection_date": inspected.isoformat(),
            "inspector_name": inspector_name or f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal'])} {random.choice(['Al-Asiri', 'Al-Ghamdi', 'Al-Harbi'])}",
            "purpose": purpose,
            "weather": random.choice(["Sunny", "Partly cloudy", "Cloudy", "Hot", "Windy"]),
            "temperature_c": random.randint(18, 42),
            "queen_seen": queen_seen,
            "queen_cells_present": queen_cells > 0,
            "queen_cells_count": queen_cells,
            "eggs_seen": eggs_seen,
            "larvae_seen": queen_seen and random.choice([True, True, False]),
            "brood_pattern": random.choice(["excellent", "good", "good", "spotty", "poor", "none"]),
            "temperament_observed": random.choice(self.TEMPERAMENTS),
            "varroa_count": varroa,
            "varroa_treatment_needed": varroa > 3,
            "stores_honey_frames": random.randint(0, 10),
            "stores_pollen_frames": random.randint(0, 6),
            "pests_seen": random.sample(["Wax moth", "Ants", "Small hive beetle", "Mice", "Birds", "None"], k=random.randint(1, 2)),
            "disease_suspected": random.choice(self.DISEASES),
            "action_taken": random.sample(["Added super", "Removed queen cell", "Fed sugar syrup", "Treated for varroa", "Marked queen", "Reduced entrance", "None"], k=random.randint(1, 3)),
            "hive_score": random.randint(1, 10),
            "next_inspection_date": (inspected + timedelta(days=random.choice([7, 10, 14, 21, 30]))).isoformat(),
            "notes": random.choice(["", "Colony calm and productive", "Queen not found, check next week", "Low stores, add feed", "Strong flow expected"]),
        }

    @keyword("Generate Honey Harvest")
    def generate_honey_harvest(self, hive=None, apiary=None, honey_type=None, season=None, harvested_days_ago=None):
        """Generates a honey harvest record with weight, moisture, price and jars.

        Arguments:
        - ``hive`` (default ``None``): Optional hive value; the default or a generated value is used when omitted.
        - ``apiary`` (default ``None``): Optional apiary value; the default or a generated value is used when omitted.
        - ``honey_type`` (default ``None``): Optional honey type override; a realistic value is chosen when omitted.
        - ``season`` (default ``None``): Optional season value; the default or a generated value is used when omitted.
        - ``harvested_days_ago`` (default ``None``): Optional day offset/value for harvested days ago; derived from today when omitted.

        Returns:
        Dictionary with keys: ``harvest_id``, ``batch_number``, ``hive_id``, ``hive_number``, ``apiary_id``, ``apiary_name``, ``region``, ``honey_type``, ``season``, ``harvest_date``, ``harvest_days_ago``, ``honey_weight_kg``, ``extracted_honey_kg``, ``moisture_percent``, ``brix``, ``jar_size_g``, ``jars_count``, ``price_per_kg``, ``total_value``, ``currency``, ``color``, ``crystallization``, ``organic``, ``lab_tested``, ``pollen_test``, ``quality_grade``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Honey Harvest |
        """
        hive = hive or self.generate_beehive()
        apiary = apiary or {"apiary_id": hive.get("apiary_id"), "apiary_name": hive.get("apiary_name"), "region": hive.get("region")}
        honey_type = honey_type or random.choice(self.HONEY_TYPES)
        if honey_type not in self.HONEY_TYPES:
            raise ValueError(f"Unsupported honey_type '{honey_type}'")
        weight = round(random.uniform(3, 45), 2)
        jar_size = random.choice([250, 500, 1000])
        jars = int(weight * 1000 / jar_size)
        price_per_kg = {"Sidr": random.uniform(450, 900), "Black Seed": random.uniform(300, 600), "Mountain Honey": random.uniform(250, 500)}.get(honey_type, random.uniform(80, 300))
        price_per_kg = round(price_per_kg, 2)
        harvested = date.today() - timedelta(days=int(harvested_days_ago) if harvested_days_ago is not None else random.randint(0, 120))
        return {
            "harvest_id": f"harv_{secrets.token_hex(5)}",
            "batch_number": f"HB-{harvested.year}-{random.randint(1000, 9999)}",
            "hive_id": hive.get("hive_id"),
            "hive_number": hive.get("hive_number"),
            "apiary_id": apiary.get("apiary_id"),
            "apiary_name": apiary.get("apiary_name"),
            "region": apiary.get("region"),
            "honey_type": honey_type,
            "season": season or random.choice(["Spring", "Summer", "Autumn", "Winter", "Sidr Season", "Acacia Season"]),
            "harvest_date": harvested.isoformat(),
            "harvest_days_ago": (date.today() - harvested).days,
            "honey_weight_kg": weight,
            "extracted_honey_kg": round(weight * random.uniform(0.82, 0.96), 2),
            "moisture_percent": round(random.uniform(14.5, 19.8), 1),
            "brix": round(random.uniform(79.0, 84.0), 1),
            "jar_size_g": jar_size,
            "jars_count": jars,
            "price_per_kg": price_per_kg,
            "total_value": round(weight * price_per_kg, 2),
            "currency": "SAR",
            "color": random.choice(["Light Amber", "Amber", "Dark Amber", "Golden", "Pale Yellow"]),
            "crystallization": random.choice(["None", "Slow", "Medium", "Fast"]),
            "organic": apiary.get("certified_organic", random.choice([True, False])),
            "lab_tested": random.choice([True, True, False]),
            "pollen_test": random.choice(["Sidr", "Acacia", "Mixed Flora", "Wildflower", "Pending"]),
            "quality_grade": random.choice(["Premium", "Grade A", "Grade A", "Grade B"]),
            "status": random.choice(["collected", "processing", "bottled", "bottled", "sold", "stored"]),
            "notes": random.choice(["", "High purity batch", "Filtered and settled", "Limited production", "Reserve stock"]),
        }

    @keyword("Generate Queen Bee Record")
    def generate_queen_bee_record(self, apiary=None, hive=None, race=None, status=None):
        """Generates a queen bee record with lineage, marking, mating and performance.

        Arguments:
        - ``apiary`` (default ``None``): Optional apiary value; the default or a generated value is used when omitted.
        - ``hive`` (default ``None``): Optional hive value; the default or a generated value is used when omitted.
        - ``race`` (default ``None``): Optional race value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``queen_id``, ``tag_number``, ``hive_id``, ``hive_number``, ``apiary_id``, ``apiary_name``, ``race``, ``birth_date``, ``introduced_date``, ``age_days``, ``age_years``, ``marked``, ``mark_color``, ``wing_clipped``, ``mated``, ``mating_location``, ``mother_queen_id``, ``temperament``, ``laying_pattern``, ``brood_viability_percent``, ``hygienic_behavior_percent``, ``varroa_resistance``, ``swarm_tendency``, ``honey_production_kg``, ``progeny_hives``, ``status``, ``replaced_at``, ``notes``.

        Example:
        | ${result}= | Generate Queen Bee Record |
        """
        apiary = apiary or self.generate_apiary()
        hive = hive or self.generate_beehive(apiary)
        race = race or random.choice(self.BEE_RACES)
        birth = date.today() - timedelta(days=random.randint(5, 1200))
        introduced = birth + timedelta(days=random.randint(15, 45))
        return {
            "queen_id": f"qn_{secrets.token_hex(4)}",
            "tag_number": f"Q-{random.randint(10000, 99999)}",
            "hive_id": hive.get("hive_id"),
            "hive_number": hive.get("hive_number"),
            "apiary_id": apiary.get("apiary_id"),
            "apiary_name": apiary.get("apiary_name"),
            "race": race,
            "birth_date": birth.isoformat(),
            "introduced_date": introduced.isoformat(),
            "age_days": (date.today() - birth).days,
            "age_years": round((date.today() - birth).days / 365.0, 1),
            "marked": random.choice([True, True, False]),
            "mark_color": random.choice(["White", "Yellow", "Red", "Green", "Blue"]),
            "wing_clipped": random.choice([True, False]),
            "mated": random.choice([True, True, True, False]),
            "mating_location": random.choice(["Apiary", "Drone Congregation Area", "Controlled Mating Station", "Unknown"]),
            "mother_queen_id": f"qn_{secrets.token_hex(3)}",
            "temperament": random.choice(self.TEMPERAMENTS),
            "laying_pattern": random.choice(["excellent", "excellent", "good", "spotty", "poor"]),
            "brood_viability_percent": round(random.uniform(65, 98), 1),
            "hygienic_behavior_percent": round(random.uniform(40, 100), 1),
            "varroa_resistance": random.choice(["high", "moderate", "low", "unknown"]),
            "swarm_tendency": random.choice(["low", "moderate", "high"]),
            "honey_production_kg": round(random.uniform(0, 60), 1),
            "progeny_hives": random.randint(0, 40),
            "status": status or random.choice(["active", "active", "active", "replaced", "dead", "sold", "virgin"]),
            "replaced_at": (date.today() - timedelta(days=random.randint(0, 30))).isoformat() if status in ("replaced", "dead") else None,
            "notes": random.choice(["", "Excellent breeder", "Selected for queen rearing", "Low swarm tendency", "Replaced due to poor laying"]),
        }

    @keyword("Generate Varroa Treatment Record")
    def generate_varroa_treatment_record(self, hive=None, treatment=None, dosage=None):
        """Generates a varroa/pest treatment record with dosage, method and follow-up.

        Arguments:
        - ``hive`` (default ``None``): Optional hive value; the default or a generated value is used when omitted.
        - ``treatment`` (default ``None``): Optional treatment dictionary used to link follow-up or invoice fields.
        - ``dosage`` (default ``None``): Optional dosage value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``treatment_id``, ``hive_id``, ``hive_number``, ``apiary_id``, ``apiary_name``, ``treatment_type``, ``target_pest``, ``dosage``, ``application_method``, ``applied_date``, ``duration_days``, ``withdrawal_period_days``, ``honey_supers_removed``, ``temperature_c``, ``varroa_count_before``, ``varroa_count_after``, ``efficacy_percent``, ``operator``, ``status``, ``follow_up_date``, ``notes``.

        Example:
        | ${result}= | Generate Varroa Treatment Record |
        """
        hive = hive or self.generate_beehive()
        treatment = treatment or random.choice(self.TREATMENTS)
        if treatment not in self.TREATMENTS:
            raise ValueError(f"Unsupported treatment '{treatment}'")
        applied = date.today() - timedelta(days=random.randint(0, 60))
        duration = random.choice([1, 7, 14, 21, 28])
        pre_count = random.randint(4, 25)
        post_count = random.randint(0, max(1, pre_count // 2))
        return {
            "treatment_id": f"trt_{secrets.token_hex(4)}",
            "hive_id": hive.get("hive_id"),
            "hive_number": hive.get("hive_number"),
            "apiary_id": hive.get("apiary_id"),
            "apiary_name": hive.get("apiary_name"),
            "treatment_type": treatment,
            "target_pest": "Varroa destructor" if "Acid" in treatment or "Thymol" in treatment else random.choice(["Varroa destructor", "Nosema", "Wax moth", "General health"]),
            "dosage": dosage or random.choice(["1 strip", "2 strips", "30 ml", "50 ml", "500 g", "1 tray", "2 g per litre"]),
            "application_method": random.choice(["Trickling", "Vaporization", "Sublimation", "Feed patty", "Hanging strips", "Spraying"]),
            "applied_date": applied.isoformat(),
            "duration_days": duration,
            "withdrawal_period_days": random.choice([0, 0, 7, 14, 21, 30]),
            "honey_supers_removed": random.choice([True, True, False]),
            "temperature_c": random.randint(12, 32),
            "varroa_count_before": pre_count,
            "varroa_count_after": post_count,
            "efficacy_percent": round(max(0.0, (pre_count - post_count) * 100.0 / pre_count), 1) if pre_count else 0.0,
            "operator": f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal'])} {random.choice(['Al-Asiri', 'Al-Ghamdi', 'Al-Harbi'])}",
            "status": random.choice(["completed", "completed", "in_progress", "planned", "failed"]),
            "follow_up_date": (applied + timedelta(days=duration + random.randint(1, 14))).isoformat(),
            "notes": random.choice(["", "Colony response good", "Check queen laying after treatment", "Keep supers off during treatment"]),
        }

    @keyword("Generate Honey Sale Order")
    def generate_honey_sale_order(self, customer_name=None, honey_type=None, quantity_kg=None, city=None):
        """Generates a honey sales order with pricing, VAT and delivery details.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``honey_type`` (default ``None``): Optional honey type override; a realistic value is chosen when omitted.
        - ``quantity_kg`` (default ``None``): Optional quantity kg value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``city``, ``delivery_address``, ``honey_type``, ``quantity_kg``, ``jar_size_g``, ``unit_price_per_kg``, ``subtotal``, ``delivery_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``delivery_date``, ``status``, ``gift_wrap``, ``created_at``, ``notes``.

        Example:
        | ${result}= | Generate Honey Sale Order |
        """
        honey_type = honey_type or random.choice(self.HONEY_TYPES)
        weight = round(float(quantity_kg), 2) if quantity_kg is not None else round(random.uniform(0.5, 20), 2)
        price_map = {"Sidr": 650, "Black Seed": 420, "Mountain Honey": 320, "Acacia": 180, "Wildflower": 140, "Clover": 120, "Citrus": 130, "Eucalyptus": 110, "Lavender": 160}
        unit_price = float(price_map.get(honey_type, 150))
        subtotal = round(unit_price * weight, 2)
        delivery_fee = random.choice([0.0, 0.0, 20.0, 30.0])
        vat = round((subtotal + delivery_fee) * 0.15, 2)
        now = self._now()
        return {
            "order_id": f"hso_{secrets.token_hex(5)}",
            "order_number": f"HS-{now.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city or random.choice(self.CITIES),
            "delivery_address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {random.choice(self.CITIES)}",
            "honey_type": honey_type,
            "quantity_kg": weight,
            "jar_size_g": random.choice([250, 500, 1000]),
            "unit_price_per_kg": unit_price,
            "subtotal": subtotal,
            "delivery_fee": delivery_fee,
            "vat": vat,
            "total": round(subtotal + delivery_fee + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Bank Transfer", "Cash on Delivery"]),
            "payment_status": random.choice(["paid", "paid", "pending", "partial"]),
            "delivery_date": (now.date() + timedelta(days=random.choice([1, 2, 3, 5, 7]))).isoformat(),
            "status": random.choice(["new", "confirmed", "packed", "shipped", "delivered", "cancelled"]),
            "gift_wrap": random.choice([True, False]),
            "created_at": self._iso(now),
            "notes": random.choice(["", "Call before delivery", "Gift message included", "Requires lab certificate copy"]),
        }
