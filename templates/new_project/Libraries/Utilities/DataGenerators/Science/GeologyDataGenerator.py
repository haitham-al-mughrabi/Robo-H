import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class GeologyDataGenerator:
    """
    Robot Framework library for geology/mining exploration test data: geological
    sites, rock samples, boreholes, core logs, mineral assays and seismic
    surveys.

    Examples:
    | ${site}= | Generate Geological Site | region="Asir" |
    | ${sample}= | Generate Rock Sample | site=${site} |
    | ${borehole}= | Generate Borehole | site=${site} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ROCK_TYPES = ["Igneous - Granite", "Igneous - Basalt", "Igneous - Rhyolite", "Sedimentary - Sandstone", "Sedimentary - Limestone", "Sedimentary - Shale", "Metamorphic - Schist", "Metamorphic - Gneiss", "Metamorphic - Marble", "Volcanic Tuff", "Quartz Vein", "Gabbro"]
    MINERALS = ["Gold", "Copper", "Iron", "Zinc", "Lead", "Silver", "Phosphate", "Bauxite", "Limestone", "Gypsum", "Silica Sand", "Rare Earth Elements", "Uranium", "Manganese", "Chromite", "Magnesite", "Barite", "Fluorite"]
    FORMATIONS = ["Jeddah Group", "Shumaysi Formation", "Wasia Formation", "Biyadh Sandstone", "Tuwaiq Mountain Limestone", "Hanifa Formation", "Jubaila Formation", "Arab Formation", "Hith Formation", "Basement Complex", "Wajid Sandstone", "Khuff Formation"]
    SITE_TYPES = ["Open Pit Mine", "Underground Mine", "Quarry", "Exploration License", "Drill Site", "Outcrop", "Mineral Prospect", "Wadi Alluvium", "Tailings Facility", "Geothermal Field", "Salt Flat", "Volcanic Field"]
    REGIONS = ["Riyadh", "Makkah", "Madinah", "Asir", "Tabuk", "Hail", "Qassim", "Eastern Province", "Jazan", "Najran", "Al Bahah", "Northern Borders", "Al Jawf"]
    DRILL_METHODS = ["Rotary Air Blast", "Reverse Circulation", "Diamond Core", "Auger", "Percussion", "Sonic", "Air Core"]
    CORE_QUALITIES = ["Excellent", "Good", "Fair", "Poor", "Lost Core"]
    ALTERATIONS = ["Fresh", "Silicified", "Chloritized", "Sericitized", "Oxidized", "Carbonatized", "Argillized", "Kaolinized", "Propylitic"]
    ORE_GRADES = ["low", "low", "moderate", "high", "very_high", "bonanza"]
    SURVEY_METHODS = ["2D Seismic Reflection", "3D Seismic Reflection", "Gravity Survey", "Magnetic Survey", "Electrical Resistivity", "Induced Polarization", "Electromagnetic", "Ground Penetrating Radar"]
    STATUSES = ["active", "active", "active", "exploration", "under_review", "suspended", "rehabilitated", "closed"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Asiri"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(GeologyDataGenerator.FIRST_NAMES)} {random.choice(GeologyDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _coords(region=None):
        bounds = {
            "Riyadh": (23.5, 25.8, 45.0, 47.5), "Makkah": (20.5, 22.8, 39.0, 41.5),
            "Madinah": (23.0, 25.0, 38.5, 41.0), "Asir": (17.5, 20.0, 41.5, 44.5),
            "Tabuk": (27.0, 29.5, 35.5, 38.5), "Hail": (26.5, 28.5, 40.5, 42.8),
            "Eastern Province": (24.0, 27.5, 48.0, 51.0), "Qassim": (25.5, 27.0, 42.5, 44.5),
        }
        lat_min, lat_max, lon_min, lon_max = bounds.get(region, (17.0, 31.0, 36.0, 50.0))
        return round(random.uniform(lat_min, lat_max), 6), round(random.uniform(lon_min, lon_max), 6)

    @keyword("Get Rock Types")
    def get_rock_types(self):
        """Returns supported rock types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Rock Types |
        """
        return list(self.ROCK_TYPES)

    @keyword("Get Mineral Types")
    def get_mineral_types(self):
        """Returns supported minerals/commodities.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Mineral Types |
        """
        return list(self.MINERALS)

    @keyword("Generate Geological Site")
    def generate_geological_site(self, name=None, site_type=None, region=None, mineral=None, status=None):
        """Generates a geological/exploration site with location, geology, area and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``site_type`` (default ``None``): Optional site type override; a realistic value is chosen when omitted.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``mineral`` (default ``None``): Optional mineral value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``site_id``, ``site_code``, ``name``, ``site_type``, ``region``, ``latitude``, ``longitude``, ``altitude_m``, ``area_hectares``, ``primary_mineral``, ``secondary_minerals``, ``main_rock_type``, ``geological_formation``, ``alteration_type``, ``estimated_reserve_tonnes``, ``average_ore_grade``, ``grade_unit``, ``strip_ratio``, ``depth_to_ore_m``, ``license_number``, ``license_owner``, ``license_expiry``, ``environmental_study_done``, ``access_road``, ``water_source_distance_km``, ``nearest_city``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Geological Site |
        """
        region = region or random.choice(self.REGIONS)
        site_type = site_type or random.choice(self.SITE_TYPES)
        if site_type not in self.SITE_TYPES:
            raise ValueError(f"Unsupported site_type '{site_type}'")
        mineral = mineral or random.choice(self.MINERALS)
        if mineral not in self.MINERALS:
            raise ValueError(f"Unsupported mineral '{mineral}'")
        lat, lon = self._coords(region)
        area = round(random.uniform(0.5, 2500), 2)
        return {
            "site_id": f"geo_{secrets.token_hex(4)}",
            "site_code": f"GS-{region[:3].upper()}-{random.randint(100, 999)}",
            "name": name or f"{region} {mineral} {random.choice(['Prospect', 'Deposit', 'Mine', 'Block', 'Quarry', 'Exploration Area'])} {random.randint(1, 99)}",
            "site_type": site_type,
            "region": region,
            "latitude": lat,
            "longitude": lon,
            "altitude_m": random.randint(10, 2300),
            "area_hectares": area,
            "primary_mineral": mineral,
            "secondary_minerals": random.sample([m for m in self.MINERALS if m != mineral], k=min(len([m for m in self.MINERALS if m != mineral]), random.randint(0, 3))),
            "main_rock_type": random.choice(self.ROCK_TYPES),
            "geological_formation": random.choice(self.FORMATIONS),
            "alteration_type": random.choice(self.ALTERATIONS),
            "estimated_reserve_tonnes": round(random.uniform(10000, 500000000), 1),
            "average_ore_grade": round(random.uniform(0.1, 25.0), 2),
            "grade_unit": random.choice(["g/t", "%", "ppm", "% P2O5", "% Al2O3"]),
            "strip_ratio": round(random.uniform(0.5, 12.0), 2) if "Open Pit" in site_type else None,
            "depth_to_ore_m": random.randint(0, 400) if "Open Pit" in site_type else random.randint(20, 800),
            "license_number": f"MIN-{random.randint(100000, 999999)}",
            "license_owner": random.choice(["Maaden", "Saudi Mining Co.", "Riyadh Exploration", "Gulf Resources", "Government Survey", "Joint Venture"]),
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 1800))).isoformat(),
            "environmental_study_done": random.choice([True, True, False]),
            "access_road": random.choice(["Paved highway", "Graded road", "Track", "Remote - 4x4 only"]),
            "water_source_distance_km": round(random.uniform(0.5, 120), 1),
            "nearest_city": random.choice(["Riyadh", "Jeddah", "Dammam", "Abha", "Tabuk", "Hail", "Buraidah"]),
            "status": status or random.choice(self.STATUSES),
            "created_at": (date.today() - timedelta(days=random.randint(30, 3000))).isoformat(),
        }

    @keyword("Generate Rock Sample")
    def generate_rock_sample(self, site=None, sample_type=None, rock_type=None, depth_m=None):
        """Generates a rock sample with field description, location, depth and lab tests.

        Arguments:
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``sample_type`` (default ``None``): Optional sample type override; a realistic value is chosen when omitted.
        - ``rock_type`` (default ``None``): Optional rock type override; a realistic value is chosen when omitted.
        - ``depth_m`` (default ``None``): Optional depth m value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``sample_id``, ``sample_number``, ``site_id``, ``site_name``, ``region``, ``latitude``, ``longitude``, ``sample_type``, ``rock_type``, ``formation``, ``alteration``, ``color``, ``grain_size``, ``texture``, ``minerals_observed``, ``depth_m``, ``weight_kg``, ``collected_at``, ``collected_date``, ``collected_by``, ``weathering``, ``oxidation``, ``vein_present``, ``vein_mineral``, ``description``, ``photo_reference``, ``storage_location``, ``status``.

        Example:
        | ${result}= | Generate Rock Sample |
        """
        site = site or self.generate_geological_site()
        sample_type = sample_type or random.choice(["Outcrop Grab", "Chip Sample", "Core Sample", "Grab Sample", "Channel Sample", "Soil Sample", "Stream Sediment"])
        rock_type = rock_type or site.get("main_rock_type", random.choice(self.ROCK_TYPES))
        if rock_type not in self.ROCK_TYPES:
            rock_type = random.choice(self.ROCK_TYPES)
        depth = float(depth_m) if depth_m is not None else round(random.uniform(0, 350), 1) if sample_type == "Core Sample" else 0.0
        collected = date.today() - timedelta(days=random.randint(0, 90))
        return {
            "sample_id": f"rsmp_{secrets.token_hex(4)}",
            "sample_number": f"S-{site.get('site_code', 'GS')}-{random.randint(1000, 9999)}",
            "site_id": site.get("site_id"),
            "site_name": site.get("name"),
            "region": site.get("region"),
            "latitude": site.get("latitude"),
            "longitude": site.get("longitude"),
            "sample_type": sample_type,
            "rock_type": rock_type,
            "formation": site.get("geological_formation", random.choice(self.FORMATIONS)),
            "alteration": random.choice(self.ALTERATIONS),
            "color": random.choice(["Grey", "White", "Pink", "Black", "Brown", "Reddish", "Greenish", "Buff", "Dark Grey"]),
            "grain_size": random.choice(["Fine", "Medium", "Coarse", "Very Coarse", "Porphyritic", "Aphanitic", "Glassy"]),
            "texture": random.choice(["Equigranular", "Porphyritic", "Vesicular", "Foliated", "Laminated", "Massive", "Fractured"]),
            "minerals_observed": random.sample(["Quartz", "Feldspar", "Mica", "Calcite", "Pyrite", "Chalcopyrite", "Galena", "Sphalerite", "Hematite", "Magnetite", "Gypsum", "Olivine"], k=random.randint(2, 5)),
            "depth_m": depth,
            "weight_kg": round(random.uniform(0.2, 15.0), 2),
            "collected_at": self._iso(self._now() - timedelta(days=(date.today() - collected).days)),
            "collected_date": collected.isoformat(),
            "collected_by": self._person(),
            "weathering": random.choice(["Fresh", "Slightly Weathered", "Moderately Weathered", "Highly Weathered", "Heavily Weathered"]),
            "oxidation": random.choice([False, False, True]),
            "vein_present": random.choice([False, False, True]),
            "vein_mineral": random.choice(["Quartz", "Calcite", "Barite", "Sulfide", "None"]),
            "description": f"{rock_type} with {random.choice(['massive', 'banded', 'brecciated', 'sheared', 'jointed'])} structure",
            "photo_reference": f"PHOTO-{random.randint(10000, 99999)}",
            "storage_location": random.choice(["Lab Sample Room A", "Core Shed 1", "Core Shed 2", "Museum Collection", "Site Storage", "Dispatched to Lab"]),
            "status": random.choice(["collected", "in_transit", "received", "tested", "archived", "lost"]),
        }

    @keyword("Generate Borehole")
    def generate_borehole(self, site=None, borehole_name=None, drill_method=None, target_depth_m=None, status=None):
        """Generates a borehole with collar coordinates, planned/actual depth, casing and status.

        Arguments:
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``borehole_name`` (default ``None``): Optional borehole name override; a realistic value is chosen when omitted.
        - ``drill_method`` (default ``None``): Optional drill method value; the default or a generated value is used when omitted.
        - ``target_depth_m`` (default ``None``): Optional target depth m value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``borehole_id``, ``borehole_id_code``, ``site_id``, ``site_name``, ``region``, ``latitude``, ``longitude``, ``elevation_m``, ``azimuth_deg``, ``dip_deg``, ``drill_method``, ``rig_name``, ``planned_depth_m``, ``actual_depth_m``, ``progress_percent``, ``casing_diameter_mm``, ``casing_depth_m``, ``core_diameter_mm``, ``core_recovery_percent``, ``water_strike_depth_m``, ``water_flow_lpm``, ``start_date``, ``end_date``, ``drill_crew``, ``supervisor``, ``survey_done``, ``logged``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Borehole |
        """
        site = site or self.generate_geological_site()
        drill_method = drill_method or random.choice(self.DRILL_METHODS)
        if drill_method not in self.DRILL_METHODS:
            drill_method = random.choice(self.DRILL_METHODS)
        planned = float(target_depth_m) if target_depth_m is not None else round(random.uniform(30, 800), 1)
        actual = round(planned * random.uniform(0.85, 1.05), 1) if status in ("completed", "abandoned") else round(planned * random.uniform(0, 0.7), 1)
        lat, lon = self._coords(site.get("region"))
        return {
            "borehole_id": f"bh_{secrets.token_hex(4)}",
            "borehole_id_code": borehole_name or f"BH-{site.get('site_code', 'GS')}-{random.randint(1, 99):02d}",
            "site_id": site.get("site_id"),
            "site_name": site.get("name"),
            "region": site.get("region"),
            "latitude": lat,
            "longitude": lon,
            "elevation_m": site.get("altitude_m", random.randint(50, 2000)),
            "azimuth_deg": random.randint(0, 359),
            "dip_deg": random.choice([90, 90, 90, 80, 75, 65, 60]),
            "drill_method": drill_method,
            "rig_name": random.choice(["Rig 1", "Rig 2", "Rig 3", "RC Rig A", "Core Rig B", "Contractor Rig"]),
            "planned_depth_m": planned,
            "actual_depth_m": actual,
            "progress_percent": round(actual * 100.0 / max(1.0, planned), 1),
            "casing_diameter_mm": random.choice([76, 96, 114, 150, 200]),
            "casing_depth_m": round(min(actual, random.uniform(5, 60)), 1),
            "core_diameter_mm": random.choice([40, 47, 50, 61, 76, 84]) if "Core" in drill_method else None,
            "core_recovery_percent": round(random.uniform(65, 100), 1) if "Core" in drill_method else None,
            "water_strike_depth_m": round(random.uniform(5, planned), 1) if random.random() < 0.4 else None,
            "water_flow_lpm": random.randint(0, 500) if random.random() < 0.25 else None,
            "start_date": (date.today() - timedelta(days=random.randint(5, 120))).isoformat(),
            "end_date": (date.today() - timedelta(days=random.randint(0, 5))).isoformat() if status in ("completed", "abandoned") else None,
            "drill_crew": [self._person() for _ in range(random.randint(2, 5))],
            "supervisor": self._person(),
            "survey_done": random.choice([True, True, False]),
            "logged": random.choice([True, False]) if actual > 0 else False,
            "status": status or random.choice(["planned", "drilling", "drilling", "completed", "completed", "suspended", "abandoned"]),
            "notes": random.choice(["", "Lost circulation at 45m", "Encountered quartz vein", "Rig moved to next hole", "Water inflow affected drilling"]),
        }

    @keyword("Generate Core Log Interval")
    def generate_core_log_interval(self, borehole=None, sample=None, from_depth_m=None, to_depth_m=None, geologist_name=None):
        """Generates a core log interval with lithology, alteration, recovery, RQD and description.

        Arguments:
        - ``borehole`` (default ``None``): Optional borehole value; the default or a generated value is used when omitted.
        - ``sample`` (default ``None``): Optional sample value; the default or a generated value is used when omitted.
        - ``from_depth_m`` (default ``None``): Optional from depth m value; the default or a generated value is used when omitted.
        - ``to_depth_m`` (default ``None``): Optional to depth m value; the default or a generated value is used when omitted.
        - ``geologist_name`` (default ``None``): Optional geologist name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``log_id``, ``borehole_id``, ``borehole_code``, ``site_id``, ``from_depth_m``, ``to_depth_m``, ``interval_length_m``, ``rock_type``, ``weathering``, ``alteration``, ``structure``, ``mineralization_type``, ``minerals``, ``rock_color``, ``grain_size``, ``recovery_m``, ``recovery_percent``, ``rqd_m``, ``rqd_percent``, ``core_quality``, ``fractures_per_m``, ``oxidation_percent``, ``contacts``, ``description``, ``logged_by``, ``logged_date``, ``photos_count``, ``status``.

        Example:
        | ${result}= | Generate Core Log Interval |
        """
        borehole = borehole or self.generate_borehole(status="completed")
        total_depth = float(borehole.get("actual_depth_m", 100))
        start = float(from_depth_m) if from_depth_m is not None else round(random.uniform(0, max(0.0, total_depth - 2)), 1)
        end = float(to_depth_m) if to_depth_m is not None else round(min(total_depth, start + random.uniform(0.5, 15)), 1)
        length = round(max(0.1, end - start), 2)
        recovered = round(length * random.uniform(0.55, 1.0), 2)
        rqd = round(length * random.uniform(0.3, 0.95), 2)
        return {
            "log_id": f"clog_{secrets.token_hex(4)}",
            "borehole_id": borehole.get("borehole_id"),
            "borehole_code": borehole.get("borehole_id_code"),
            "site_id": borehole.get("site_id"),
            "from_depth_m": start,
            "to_depth_m": end,
            "interval_length_m": length,
            "rock_type": random.choice(self.ROCK_TYPES),
            "weathering": random.choice(["Fresh", "Slightly Weathered", "Moderately Weathered", "Highly Weathered"]),
            "alteration": random.choice(self.ALTERATIONS),
            "structure": random.choice(["Massive", "Banded", "Foliated", "Brecciated", "Jointed", "Fractured", "Laminated"]),
            "mineralization_type": random.choice(["Disseminated", "Vein", "Stockwork", "Massive Sulfide", "Banded", "Oxide Cap", "None"]),
            "minerals": random.sample(["Calcite", "Pyrite", "Sphalerite", "Galena", "Hematite", "Magnetite", "Silicification", "Kaolinite", "Chlorite"], k=random.randint(2, 5)),
            "rock_color": random.choice(["Grey", "Green", "Brown", "White", "Black", "Reddish", "Buff"]),
            "grain_size": random.choice(["Fine", "Medium", "Coarse", "Porphyritic"]),
            "recovery_m": recovered,
            "recovery_percent": round(recovered * 100.0 / length, 1),
            "rqd_m": rqd,
            "rqd_percent": round(rqd * 100.0 / length, 1),
            "core_quality": random.choice(self.CORE_QUALITIES) if "Core" in str(borehole.get("drill_method", "")) else None,
            "fractures_per_m": random.randint(0, 25),
            "oxidation_percent": random.randint(0, 100),
            "contacts": random.choice(["sharp", "gradational", "faulted", "unconformable"]),
            "description": f"{random.choice(self.ROCK_TYPES)} with {random.choice(['quartz veining', 'iron staining', 'sulfide mineralization', 'fractured zones'])}",
            "logged_by": geologist_name or self._person(),
            "logged_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "photos_count": random.randint(0, 8),
            "status": random.choice(["logged", "logged", "reviewed", "pending_review", "revised"]),
        }

    @keyword("Generate Mineral Assay")
    def generate_mineral_assay(self, sample=None, borehole=None, mineral=None, lab_name=None, status=None):
        """Generates a mineral assay result with grades, detection limit, lab and QA status.

        Arguments:
        - ``sample`` (default ``None``): Optional sample value; the default or a generated value is used when omitted.
        - ``borehole`` (default ``None``): Optional borehole value; the default or a generated value is used when omitted.
        - ``mineral`` (default ``None``): Optional mineral value; the default or a generated value is used when omitted.
        - ``lab_name`` (default ``None``): Optional lab name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``assay_id``, ``assay_number``, ``sample_id``, ``sample_number``, ``site_id``, ``borehole_id``, ``from_depth_m``, ``to_depth_m``, ``mineral``, ``grade_value``, ``grade_unit``, ``grade_classification``, ``detection_limit``, ``upper_detection``, ``method``, ``lab_name``, ``lab_accreditation``, ``submitted_date``, ``received_date``, ``reported_date``, ``prepared_by``, ``reviewed_by``, ``qa_qc_passed``, ``standard_reference_used``, ``duplicate_check_percent``, ``over_limit``, ``reassay_required``, ``currency``, ``cost_per_sample``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mineral Assay |
        """
        sample = sample or self.generate_rock_sample()
        borehole = borehole or None
        mineral = mineral or random.choice(self.MINERALS)
        if mineral not in self.MINERALS:
            mineral = random.choice(self.MINERALS)
        lab_name = lab_name or random.choice(["ALS Arabia", "SGS Lab", "Intertek Minerals", "Bureau Veritas", "Local Geological Lab", "Maaden Lab"])
        value = round(random.uniform(0.01, 45.0), 2) if mineral in ("Gold", "Silver") else round(random.uniform(0.1, 65.0), 2)
        unit = "g/t" if mineral in ("Gold", "Silver") else ("ppm" if mineral in ("Copper", "Zinc", "Lead", "Rare Earth Elements", "Uranium") else "%")
        submitted = date.today() - timedelta(days=random.randint(1, 45))
        return {
            "assay_id": f"asy_{secrets.token_hex(4)}",
            "assay_number": f"AS-{submitted.year}-{random.randint(10000, 99999)}",
            "sample_id": sample.get("sample_id"),
            "sample_number": sample.get("sample_number"),
            "site_id": sample.get("site_id"),
            "borehole_id": (borehole or {}).get("borehole_id"),
            "from_depth_m": random.uniform(0, 200) if borehole else sample.get("depth_m"),
            "to_depth_m": random.uniform(201, 400) if borehole else sample.get("depth_m"),
            "mineral": mineral,
            "grade_value": value,
            "grade_unit": unit,
            "grade_classification": "low" if value < 1 else ("moderate" if value < 8 else ("high" if value < 25 else "very_high")),
            "detection_limit": 0.005 if unit == "g/t" else 0.1,
            "upper_detection": value * random.uniform(5, 20),
            "method": random.choice(["Fire Assay", "ICP-MS", "ICP-OES", "XRF", "AAS", "Gravimetric"]),
            "lab_name": lab_name,
            "lab_accreditation": random.choice(["ISO 17025", "ILAC", "SASO", "Internal QC"]),
            "submitted_date": submitted.isoformat(),
            "received_date": (submitted + timedelta(days=random.randint(1, 5))).isoformat(),
            "reported_date": (submitted + timedelta(days=random.randint(3, 14))).isoformat(),
            "prepared_by": self._person(),
            "reviewed_by": self._person(),
            "qa_qc_passed": random.choice([True, True, True, False]),
            "standard_reference_used": random.choice(["OREAS", "Certified Reference Material", "Blank", "Duplicate", "None"]),
            "duplicate_check_percent": round(random.uniform(85, 105), 1),
            "over_limit": random.choice([False, False, True]),
            "reassay_required": random.choice([False, False, True]),
            "currency": "SAR",
            "cost_per_sample": round(random.uniform(35, 450), 2),
            "status": status or random.choice(["submitted", "received", "in_analysis", "completed", "completed", "reported", "reassay", "cancelled"]),
            "notes": random.choice(["", "High grade intercept", "QA/QC within tolerance", "Over limit - diluted and re-run", "Check sample prep"]),
        }

    @keyword("Generate Seismic Survey")
    def generate_seismic_survey(self, site=None, method=None, area_km2=None, lines_count=None, status=None):
        """Generates a seismic/geophysical survey with coverage, lines, acquisition and processing.

        Arguments:
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.
        - ``area_km2`` (default ``None``): Optional area km2 value; the default or a generated value is used when omitted.
        - ``lines_count`` (default ``None``): Optional number of lines items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``survey_id``, ``survey_code``, ``site_id``, ``site_name``, ``region``, ``method``, ``survey_type``, ``area_km2``, ``total_line_km``, ``lines_count``, ``line_spacing_m``, ``station_spacing_m``, ``source_type``, ``receiver_type``, ``channels_count``, ``record_length_s``, ``sample_rate_ms``, ``contractor``, ``crew_count``, ``start_date``, ``end_date``, ``progress_percent``, ``data_volume_gb``, ``processing_status``, ``interpretation_available``, ``anomalies_detected``, ``target_depth_m``, ``currency``, ``budget``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Seismic Survey |
        """
        site = site or self.generate_geological_site()
        method = method or random.choice(self.SURVEY_METHODS)
        if method not in self.SURVEY_METHODS:
            method = random.choice(self.SURVEY_METHODS)
        area = round(float(area_km2), 2) if area_km2 is not None else round(random.uniform(1, 500), 2)
        lines = int(lines_count) if lines_count is not None else random.randint(1, 80)
        start = date.today() - timedelta(days=random.randint(0, 120))
        duration = random.randint(5, 90)
        return {
            "survey_id": f"srv_{secrets.token_hex(4)}",
            "survey_code": f"SVY-{start.year}-{random.randint(100, 999)}",
            "site_id": site.get("site_id"),
            "site_name": site.get("name"),
            "region": site.get("region"),
            "method": method,
            "survey_type": random.choice(["2D", "3D", "Gravity", "Magnetic", "Resistivity", "IP", "TEM", "GPR"]),
            "area_km2": area,
            "total_line_km": round(lines * random.uniform(0.5, 8.0), 1),
            "lines_count": lines,
            "line_spacing_m": random.choice([20, 40, 50, 100, 200, 250, 400]),
            "station_spacing_m": random.choice([5, 10, 20, 25, 50, 100]),
            "source_type": random.choice(["Vibroseis", "Dynamite", "Air Gun", "Hammer", "Weight Drop", "None"]),
            "receiver_type": random.choice(["Geophone", "Magnetometer", "Gravity Meter", "Hydrophone", "Electrodes"]),
            "channels_count": random.choice([24, 48, 96, 240, 480, 1000, 5000]),
            "record_length_s": random.choice([2, 4, 6, 8, 12, 16]),
            "sample_rate_ms": random.choice([0.5, 1, 2, 4]),
            "contractor": random.choice(["Saudi Geophysical", "Geotech Arabia", "ARAMCO Survey", "International Seismic Services", "Local Contractor"]),
            "crew_count": random.randint(10, 250),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration)).isoformat(),
            "progress_percent": random.choice([0, 15, 35, 60, 85, 100]),
            "data_volume_gb": round(area * random.uniform(0.5, 25), 1),
            "processing_status": random.choice(["not_started", "field_processing", "processing", "prestack_migration", "interpretation", "completed"]),
            "interpretation_available": random.choice([True, False]),
            "anomalies_detected": random.randint(0, 12),
            "target_depth_m": random.randint(100, 5000),
            "currency": "SAR",
            "budget": round(area * random.uniform(25000, 450000), 2),
            "status": status or random.choice(["planned", "approved", "acquiring", "acquiring", "completed", "completed", "processing", "cancelled"]),
            "notes": random.choice(["", "Weather delay in first week", "Access permits issued", "High-frequency source tested", "3D infill pending"]),
        }
