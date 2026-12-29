import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AgricultureDataGenerator:
    """
    Robot Framework library for agriculture/agritech test data: farms, plots,
    crop cycles, soil readings, irrigation schedules and harvests.

    Examples:
    | ${farm}= | Generate Farm |
    | ${reading}= | Generate Soil Reading |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CROP_TYPES = ["Wheat", "Barley", "Dates", "Tomatoes", "Cucumbers", "Citrus", "Olives", "Alfalfa", "Potatoes"]
    IRRIGATION_METHODS = ["Drip", "Sprinkler", "Center Pivot", "Subsurface", "Manual"]
    SOIL_TYPES = ["Sandy", "Loamy", "Clay", "Silt", "Sandy Loam"]
    REGIONS = ["Riyadh", "Qassim", "Tabuk", "Ha'il", "Al-Jawf", "AlUla", "Asir"]
    GROWTH_STAGES = ["seedling", "vegetative", "flowering", "fruiting", "maturity", "harvested"]
    FARM_STATUS = ["active", "active", "active", "fallow", "maintenance"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Crop Types")
    def get_crop_types(self):
        """Returns supported crop types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Crop Types |
        """
        return list(self.CROP_TYPES)

    @keyword("Get Irrigation Methods")
    def get_irrigation_methods(self):
        """Returns supported irrigation methods.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Irrigation Methods |
        """
        return list(self.IRRIGATION_METHODS)

    @keyword("Generate Farm")
    def generate_farm(self, name=None, region=None, area_hectares=None):
        """Generates a farm profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``area_hectares`` (default ``None``): Optional area hectares value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``farm_id``, ``name``, ``owner_name``, ``region``, ``area_hectares``, ``soil_type``, ``water_source``, ``irrigation_method``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Farm |
        """
        region = region or random.choice(self.REGIONS)
        area = float(area_hectares) if area_hectares is not None else round(random.uniform(5, 500), 1)
        return {
            "farm_id": f"frm_{secrets.token_hex(5)}",
            "name": name or f"{random.choice(['Al Noor', 'Al Wafa', 'Green Valley', 'Desert Bloom', 'Al Safa'])} Farm",
            "owner_name": f"{random.choice(['Ahmed', 'Khalid', 'Saud', 'Fahad', 'Nasser'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
            "region": region,
            "area_hectares": area,
            "soil_type": random.choice(self.SOIL_TYPES),
            "water_source": random.choice(["Well", "Municipal", "Treated Wastewater", "Desalination", "Rainwater"]),
            "irrigation_method": random.choice(self.IRRIGATION_METHODS),
            "status": random.choice(self.FARM_STATUS),
            "created_at": (date.today() - timedelta(days=random.randint(30, 1000))).isoformat(),
        }

    @keyword("Generate Plot")
    def generate_plot(self, farm=None, crop_type=None):
        """Generates a farm plot/field with area and assigned crop.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``crop_type`` (default ``None``): Optional crop type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``plot_id``, ``farm_id``, ``name``, ``area_hectares``, ``crop_type``, ``soil_type``, ``status``.

        Example:
        | ${result}= | Generate Plot |
        """
        farm = farm or self.generate_farm()
        crop = crop_type or random.choice(self.CROP_TYPES)
        if crop not in self.CROP_TYPES:
            raise ValueError(f"Unsupported crop_type '{crop}'")
        farm_area = float(farm.get("area_hectares", 50.0))
        return {
            "plot_id": f"plt_{secrets.token_hex(4)}",
            "farm_id": farm.get("farm_id"),
            "name": f"Plot {random.choice(['A', 'B', 'C', 'D', 'E'])}{random.randint(1, 20)}",
            "area_hectares": round(random.uniform(0.5, max(1.0, farm_area * 0.4)), 1),
            "crop_type": crop,
            "soil_type": farm.get("soil_type", random.choice(self.SOIL_TYPES)),
            "status": random.choice(["planted", "planted", "growing", "harvested", "fallow"]),
        }

    @keyword("Generate Crop Cycle")
    def generate_crop_cycle(self, plot=None, crop_type=None):
        """Generates a crop growth cycle with dates and expected yield.

        Arguments:
        - ``plot`` (default ``None``): Optional plot value; the default or a generated value is used when omitted.
        - ``crop_type`` (default ``None``): Optional crop type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``cycle_id``, ``plot_id``, ``farm_id``, ``crop_type``, ``planted_date``, ``expected_harvest_date``, ``growth_stage``, ``expected_yield_tons``, ``irrigation_method``.

        Example:
        | ${result}= | Generate Crop Cycle |
        """
        plot = plot or self.generate_plot()
        crop = crop_type or plot.get("crop_type", random.choice(self.CROP_TYPES))
        planted = date.today() - timedelta(days=random.randint(5, 90))
        duration = random.randint(70, 180)
        expected_harvest = planted + timedelta(days=duration)
        return {
            "cycle_id": f"cyc_{secrets.token_hex(4)}",
            "plot_id": plot.get("plot_id"),
            "farm_id": plot.get("farm_id"),
            "crop_type": crop,
            "planted_date": planted.isoformat(),
            "expected_harvest_date": expected_harvest.isoformat(),
            "growth_stage": random.choice(self.GROWTH_STAGES),
            "expected_yield_tons": round(float(plot.get("area_hectares", 2.0)) * random.uniform(2.5, 9.0), 2),
            "irrigation_method": random.choice(self.IRRIGATION_METHODS),
        }

    @keyword("Generate Soil Reading")
    def generate_soil_reading(self, plot=None, timestamp=None):
        """Generates a soil sensor reading with plausible agronomic values.

        Arguments:
        - ``plot`` (default ``None``): Optional plot value; the default or a generated value is used when omitted.
        - ``timestamp`` (default ``None``): Optional timestamp value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``reading_id``, ``plot_id``, ``timestamp``, ``ph``, ``moisture_percent``, ``temperature_c``, ``nitrogen_ppm``, ``phosphorus_ppm``, ``potassium_ppm``, ``conductivity_ds_m``, ``status``.

        Example:
        | ${result}= | Generate Soil Reading |
        """
        plot = plot or self.generate_plot()
        ph = round(random.uniform(5.8, 8.4), 2)
        moisture = round(random.uniform(8, 65), 1)
        if ph < 6.0:
            status = "acidic"
        elif ph > 8.0:
            status = "alkaline"
        else:
            status = "optimal"
        return {
            "reading_id": f"srd_{secrets.token_hex(5)}",
            "plot_id": plot.get("plot_id"),
            "timestamp": timestamp or self._iso(self._now()),
            "ph": ph,
            "moisture_percent": moisture,
            "temperature_c": round(random.uniform(12, 42), 1),
            "nitrogen_ppm": round(random.uniform(10, 120), 1),
            "phosphorus_ppm": round(random.uniform(5, 80), 1),
            "potassium_ppm": round(random.uniform(50, 350), 1),
            "conductivity_ds_m": round(random.uniform(0.2, 4.5), 2),
            "status": status,
        }

    @keyword("Generate Irrigation Schedule")
    def generate_irrigation_schedule(self, plot=None, start_date=None):
        """Generates an irrigation schedule for a plot.

        Arguments:
        - ``plot`` (default ``None``): Optional plot value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).

        Returns:
        Dictionary with keys: ``schedule_id``, ``plot_id``, ``method``, ``start_date``, ``frequency_days``, ``duration_minutes``, ``water_liters_per_run``, ``time_of_day``, ``next_run_date``, ``active``.

        Example:
        | ${result}= | Generate Irrigation Schedule |
        """
        plot = plot or self.generate_plot()
        start = date.fromisoformat(str(start_date)) if start_date else date.today()
        interval = random.choice([1, 2, 3])
        duration = random.randint(10, 180)
        liters = round(float(plot.get("area_hectares", 1.0)) * duration * random.uniform(1.5, 5.0), 1)
        return {
            "schedule_id": f"irr_{secrets.token_hex(4)}",
            "plot_id": plot.get("plot_id"),
            "method": plot.get("irrigation_method", random.choice(self.IRRIGATION_METHODS)),
            "start_date": start.isoformat(),
            "frequency_days": interval,
            "duration_minutes": duration,
            "water_liters_per_run": liters,
            "time_of_day": f"{random.randint(4, 7):02d}:00",
            "next_run_date": (start + timedelta(days=interval)).isoformat(),
            "active": random.choice([True, True, False]),
        }

    @keyword("Generate Harvest Record")
    def generate_harvest_record(self, plot=None, crop_cycle=None, actual_yield_tons=None):
        """Generates a harvest record with yield and quality grade.

        Arguments:
        - ``plot`` (default ``None``): Optional plot value; the default or a generated value is used when omitted.
        - ``crop_cycle`` (default ``None``): Optional crop cycle value; the default or a generated value is used when omitted.
        - ``actual_yield_tons`` (default ``None``): Optional actual yield tons value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``harvest_id``, ``plot_id``, ``cycle_id``, ``farm_id``, ``crop_type``, ``harvest_date``, ``expected_yield_tons``, ``actual_yield_tons``, ``yield_variance_percent``, ``quality_grade``, ``moisture_percent``.

        Example:
        | ${result}= | Generate Harvest Record |
        """
        plot = plot or self.generate_plot()
        cycle = crop_cycle or self.generate_crop_cycle(plot=plot)
        expected = float(cycle.get("expected_yield_tons", 10.0))
        actual = round(float(actual_yield_tons), 2) if actual_yield_tons is not None else round(expected * random.uniform(0.75, 1.15), 2)
        return {
            "harvest_id": f"hrv_{secrets.token_hex(4)}",
            "plot_id": plot.get("plot_id"),
            "cycle_id": cycle.get("cycle_id"),
            "farm_id": plot.get("farm_id"),
            "crop_type": cycle.get("crop_type"),
            "harvest_date": date.today().isoformat(),
            "expected_yield_tons": expected,
            "actual_yield_tons": actual,
            "yield_variance_percent": round((actual - expected) / expected * 100, 1) if expected else 0.0,
            "quality_grade": random.choice(["A", "A", "B", "C"]),
            "moisture_percent": round(random.uniform(8, 20), 1),
        }
