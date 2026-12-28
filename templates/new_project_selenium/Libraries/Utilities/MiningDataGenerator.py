import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MiningDataGenerator:
    """
    Robot Framework library for mining/industrial test data: mine sites, ore
    samples, extraction shifts, equipment and assay results.

    Examples:
    | ${site}= | Generate Mine Site |
    | ${sample}= | Generate Ore Sample | site=${site} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MINERAL_TYPES = ["Gold", "Copper", "Iron Ore", "Phosphate", "Bauxite", "Zinc", "Limestone", "Silver"]
    SITE_TYPES = ["Open Pit", "Underground", "Quarry", "Processing Plant"]
    EQUIPMENT_TYPES = ["Excavator", "Haul Truck", "Drill Rig", "Loader", "Crusher", "Conveyor", "Bulldozer"]
    EQUIPMENT_STATUSES = ["operating", "operating", "operating", "idle", "maintenance", "breakdown"]
    SAMPLE_TYPES = ["Core", "Chip", "Grab", "Composite", "Tailings"]
    SHIFT_NAMES = ["day", "night"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Tabuk", "AlUla", "Waad Al-Shamal"]
    GRADES = {
        "Gold": ("g/t", 0.5, 8.0),
        "Copper": ("%", 0.2, 5.0),
        "Iron Ore": ("%", 25.0, 68.0),
        "Phosphate": ("%", 15.0, 34.0),
        "Bauxite": ("%", 30.0, 55.0),
        "Zinc": ("%", 1.0, 12.0),
        "Limestone": ("%", 70.0, 98.0),
        "Silver": ("g/t", 5.0, 120.0),
    }

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Mineral Types")
    def get_mineral_types(self):
        """Returns supported mineral/ore types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Mineral Types |
        """
        return list(self.MINERAL_TYPES)

    @keyword("Get Equipment Types")
    def get_equipment_types(self):
        """Returns supported mining equipment types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Equipment Types |
        """
        return list(self.EQUIPMENT_TYPES)

    @keyword("Generate Mine Site")
    def generate_mine_site(self, name=None, mineral=None, site_type=None, city=None):
        """Generates a mine site/operation profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``mineral`` (default ``None``): Optional mineral value; the default or a generated value is used when omitted.
        - ``site_type`` (default ``None``): Optional site type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``site_id``, ``name``, ``mineral``, ``site_type``, ``city``, ``latitude``, ``longitude``, ``licensed_area_km2``, ``annual_capacity_tons``, ``license_expiry``, ``status``, ``operating_company``.

        Example:
        | ${result}= | Generate Mine Site |
        """
        mineral = mineral or random.choice(self.MINERAL_TYPES)
        if mineral not in self.MINERAL_TYPES:
            raise ValueError(f"Unsupported mineral '{mineral}'")
        city = city or random.choice(self.CITIES)
        return {
            "site_id": f"mine_{secrets.token_hex(4)}",
            "name": name or f"{city} {mineral} {random.choice(['Mine', 'Project', 'Operation'])} {random.randint(1, 99)}",
            "mineral": mineral,
            "site_type": site_type or random.choice(self.SITE_TYPES),
            "city": city,
            "latitude": round(random.uniform(20.0, 31.0), 5),
            "longitude": round(random.uniform(36.0, 50.0), 5),
            "licensed_area_km2": round(random.uniform(1, 500), 1),
            "annual_capacity_tons": random.randint(10000, 20000000),
            "license_expiry": (date.today() + timedelta(days=random.randint(90, 3000))).isoformat(),
            "status": random.choice(["active", "active", "active", "under_construction", "care_and_maintenance", "closed"]),
            "operating_company": random.choice(["Maaden", "Saudi Aramco Mining", "Barrick", "Al Noor Mining", "Red Sea Resources"]),
        }

    @keyword("Generate Mining Equipment")
    def generate_mining_equipment(self, site=None, equipment_type=None, status=None):
        """Generates a mining equipment unit assigned to a site.

        Arguments:
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``equipment_type`` (default ``None``): Optional equipment type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``equipment_id``, ``fleet_number``, ``site_id``, ``equipment_type``, ``make``, ``model``, ``year``, ``status``, ``operating_hours``, ``fuel_type``, ``operator_id``, ``last_service_hours``.

        Example:
        | ${result}= | Generate Mining Equipment |
        """
        site = site or self.generate_mine_site()
        equipment_type = equipment_type or random.choice(self.EQUIPMENT_TYPES)
        if equipment_type not in self.EQUIPMENT_TYPES:
            raise ValueError(f"Unsupported equipment_type '{equipment_type}'")
        return {
            "equipment_id": f"eqp_{secrets.token_hex(4)}",
            "fleet_number": f"{equipment_type[:3].upper()}-{random.randint(100, 999)}",
            "site_id": site.get("site_id"),
            "equipment_type": equipment_type,
            "make": random.choice(["Caterpillar", "Komatsu", "Sandvik", "Hitachi", "Liebherr", "Metso"]),
            "model": f"M{random.randint(1000, 9999)}",
            "year": random.randint(2010, 2026),
            "status": status or random.choice(self.EQUIPMENT_STATUSES),
            "operating_hours": random.randint(500, 45000),
            "fuel_type": "Electric" if random.random() < 0.2 else "Diesel",
            "operator_id": f"op_{secrets.token_hex(3)}" if random.random() < 0.8 else None,
            "last_service_hours": random.randint(100, 40000),
        }

    @keyword("Generate Ore Sample")
    def generate_ore_sample(self, site=None, mineral=None, sample_type=None):
        """Generates an ore sample record with grade and location.

        Arguments:
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``mineral`` (default ``None``): Optional mineral value; the default or a generated value is used when omitted.
        - ``sample_type`` (default ``None``): Optional sample type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``sample_id``, ``site_id``, ``mineral``, ``sample_type``, ``sample_weight_kg``, ``grade``, ``grade_unit``, ``depth_m``, ``coordinates``, ``sampled_at``, ``collected_by``, ``status``, ``lat``, ``lon``.

        Example:
        | ${result}= | Generate Ore Sample |
        """
        site = site or self.generate_mine_site()
        mineral = mineral or site.get("mineral", random.choice(self.MINERAL_TYPES))
        unit, low, high = self.GRADES.get(mineral, ("%", 0.0, 100.0))
        grade = round(random.uniform(low, high), 2)
        return {
            "sample_id": f"smp_{secrets.token_hex(5)}",
            "site_id": site.get("site_id"),
            "mineral": mineral,
            "sample_type": sample_type or random.choice(self.SAMPLE_TYPES),
            "sample_weight_kg": round(random.uniform(0.5, 25), 2),
            "grade": grade,
            "grade_unit": unit,
            "depth_m": round(random.uniform(0, 500), 1),
            "coordinates": {
                "lat": round(random.uniform(20.0, 31.0), 5),
                "lon": round(random.uniform(36.0, 50.0), 5),
            },
            "sampled_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
            "collected_by": f"geo_{secrets.token_hex(3)}",
            "status": random.choice(["collected", "in_lab", "analyzed", "archived"]),
        }

    @keyword("Generate Assay Result")
    def generate_assay_result(self, sample=None, lab_name=None):
        """Generates a lab assay result for an ore sample.

        Arguments:
        - ``sample`` (default ``None``): Optional sample value; the default or a generated value is used when omitted.
        - ``lab_name`` (default ``None``): Optional lab name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``assay_id``, ``sample_id``, ``site_id``, ``lab_name``, ``mineral``, ``reported_grade``, ``grade_unit``, ``moisture_percent``, ``recovery_percent``, ``contaminants``, ``status``, ``analyzed_at``, ``analyst``.

        Example:
        | ${result}= | Generate Assay Result |
        """
        sample = sample or self.generate_ore_sample()
        unit, low, high = self.GRADES.get(sample.get("mineral", "Copper"), ("%", 0.0, 100.0))
        report_grade = round(max(0, float(sample.get("grade", (low + high) / 2)) * random.uniform(0.9, 1.08)), 2)
        return {
            "assay_id": f"asy_{secrets.token_hex(5)}",
            "sample_id": sample.get("sample_id"),
            "site_id": sample.get("site_id"),
            "lab_name": lab_name or random.choice(["SGS Arabia", "ALS Laboratory", "Intertek", "Saudi Geological Survey Lab"]),
            "mineral": sample.get("mineral"),
            "reported_grade": report_grade,
            "grade_unit": unit,
            "moisture_percent": round(random.uniform(0.5, 12.0), 2),
            "recovery_percent": round(random.uniform(70, 98), 1),
            "contaminants": random.sample(["Arsenic", "Sulfur", "Silica", "Lead", "Cadmium"], k=random.randint(0, 2)),
            "status": random.choice(["preliminary", "final", "final", "recheck"]),
            "analyzed_at": self._iso(self._now()),
            "analyst": f"lab_{secrets.token_hex(3)}",
        }

    @keyword("Generate Extraction Shift")
    def generate_extraction_shift(self, site=None, equipment=None, shift=None):
        """Generates a production shift record with tonnage and grade.

        Arguments:
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``equipment`` (default ``None``): Optional pool equipment dictionary used to link repair fields.
        - ``shift`` (default ``None``): Optional shift value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shift_record_id``, ``site_id``, ``equipment_id``, ``shift``, ``date``, ``supervisor``, ``operators``, ``ore_tons_extracted``, ``waste_tons_moved``, ``average_grade``, ``grade_unit``, ``fuel_liters``, ``downtime_minutes``, ``incidents``, ``status``.

        Example:
        | ${result}= | Generate Extraction Shift |
        """
        site = site or self.generate_mine_site()
        equipment = equipment or self.generate_mining_equipment(site)
        shift = shift or random.choice(self.SHIFT_NAMES)
        tons = random.randint(100, 25000)
        unit, low, high = self.GRADES.get(site.get("mineral", "Copper"), ("%", 0.0, 100.0))
        return {
            "shift_record_id": f"shf_{secrets.token_hex(5)}",
            "site_id": site.get("site_id"),
            "equipment_id": equipment.get("equipment_id"),
            "shift": shift,
            "date": date.today().isoformat(),
            "supervisor": f"sup_{secrets.token_hex(3)}",
            "operators": random.randint(2, 20),
            "ore_tons_extracted": tons,
            "waste_tons_moved": random.randint(tons, tons * 4),
            "average_grade": round(random.uniform(low, high), 2),
            "grade_unit": unit,
            "fuel_liters": random.randint(100, 12000),
            "downtime_minutes": random.randint(0, 240),
            "incidents": random.randint(0, 1),
            "status": random.choice(["completed", "completed", "in_progress", "cancelled"]),
        }
