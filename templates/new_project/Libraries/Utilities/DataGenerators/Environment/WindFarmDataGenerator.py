import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class WindFarmDataGenerator:
    """
    Robot Framework library for wind-farm test data: wind farms, turbines,
    technicians, production reports, maintenance, inspections, power purchase
    agreements, incidents, curtailment events and invoices.

    Generators are dynamic, derive generation, revenue and losses from turbine
    ratings and conditions and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${farm}= | Generate Wind Farm | city=Tabuk |
    | ${turbine}= | Generate Wind Turbine | rated_mw=3.6 |
    | ${report}= | Generate Wind Production Report | turbine=${turbine} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TURBINE_MODELS = ["Vestas V150-4.2", "Siemens Gamesa SG 3.4-145", "GE 2.8-127", "Nordex N149", "Goldwind GW 140", "Enercon E-138", "Mingyang MySE 4.0", "Suzlon S120"]
    MAINTENANCE_TYPES = ["Blade inspection", "Gearbox oil change", "Generator service", "Nacelle inspection", "Tower bolt check", "Yaw system service", "Pitch system calibration", "Annual service", "Vibration analysis"]
    INCIDENT_TYPES = ["Blade damage", "Gearbox fault", "Generator fault", "Lightning strike", "Grid trip", "Hydraulic leak", "Sensor failure", "Fire alarm", "Tower vibration"]
    CITIES = ["Tabuk", "AlUla", "Yanbu", "Jeddah", "Dammam", "Riyadh", "Taif", "Abha", "Qassim"]
    REGIONS = ["Northern Region", "Western Region", "Eastern Region", "Central Region", "Southern Region", "Red Sea Coast", "Mountain Ridge", "Desert Plateau"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    FARM_NAMES = ["North Wind Farm", "Desert Breeze", "Coastal Wind Park", "AlUla Wind", "Red Sea Wind", "Skyline Wind Farm", "Green Horizon", "Mountain Wind"]
    BUYERS = ["Saudi Electricity Company", "Marafiq", "Industrial Power Corp", "Gulf Energy", "Red Sea Utilities", "National Grid", "Desert Industries"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(WindFarmDataGenerator.FIRST_NAMES)} {random.choice(WindFarmDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Wind Farm Turbine Models")
    def get_wind_farm_turbine_models(self):
        """Returns supported wind turbine models.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Wind Farm Turbine Models |
        """
        return list(self.TURBINE_MODELS)

    @keyword("Get Wind Farm Maintenance Types")
    def get_wind_farm_maintenance_types(self):
        """Returns supported wind-turbine maintenance types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Wind Farm Maintenance Types |
        """
        return list(self.MAINTENANCE_TYPES)

    @keyword("Generate Wind Farm")
    def generate_wind_farm(self, name=None, city=None, turbine_count=None, status=None, overrides=None):
        """Generates a wind farm with turbines, capacity, grid connection, PPA and revenue.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``turbine_count`` (default ``None``): Optional number of turbine items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``farm_id``, ``farm_code``, ``name``, ``owner_company``, ``operator_name``, ``site_manager``, ``city``, ``region``, ``address``, ``phone``, ``email``, ``website``, ``turbine_count``, ``turbine_models``, ``rated_mw_per_turbine``, ``total_capacity_mw``, ``hub_height_m``, ``rotor_diameter_m``, ``wind_class``, ``grid_connection``, ``substation``, ``average_wind_speed_ms``, ``capacity_factor_percent``, ``annual_production_gwh``, ``ppa_tariff_sar_per_mwh``, ``ppa_term_years``, ``commissioned_date``, ``scada_system``, ``staff_count``, ``visitor_center``, ``environmental_permit``, ``rating``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wind Farm |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.FARM_NAMES)} {city}"
        turbines = int(turbine_count) if turbine_count is not None else random.randint(8, 120)
        rated_mw = random.choice([2.8, 3.4, 3.6, 4.0, 4.2, 5.0, 5.5])
        capacity = round(turbines * rated_mw, 1)
        tariff = round(random.uniform(80, 220), 2)
        record = {
            "farm_id": f"wfd_{secrets.token_hex(4)}",
            "farm_code": f"WF-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_company": random.choice(["Saudi Wind Energy", "Desert Renewables", "Gulf Power", "Green Future", "Red Sea Energy", "North Wind Holdings"]),
            "operator_name": self._person(),
            "site_manager": self._person(),
            "city": city,
            "region": random.choice(self.REGIONS),
            "address": f"{random.choice(['Coastal Road', 'Desert Highway', 'Mountain Road', 'Industrial Road'])} km {random.randint(5, 180)}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"ops_{secrets.token_hex(3)}@windfarm.example.sa",
            "website": f"https://www.windfarm_{secrets.token_hex(2)}.example.sa",
            "turbine_count": turbines,
            "turbine_models": random.sample(self.TURBINE_MODELS, k=random.randint(1, 3)),
            "rated_mw_per_turbine": rated_mw,
            "total_capacity_mw": capacity,
            "hub_height_m": random.choice([90, 105, 120, 135, 150, 165]),
            "rotor_diameter_m": random.choice([120, 127, 132, 140, 145, 150, 155]),
            "wind_class": random.choice(["IEC I", "IEC II", "IEC III", "Low Wind Speed", "High Wind Speed"]),
            "grid_connection": random.choice(["33 kV", "110 kV", "132 kV", "220 kV", "380 kV"]),
            "substation": f"Substation {random.choice('ABCDEFG')}",
            "average_wind_speed_ms": round(random.uniform(5.0, 11.5), 1),
            "capacity_factor_percent": round(random.uniform(25, 52), 1),
            "annual_production_gwh": round(capacity * random.uniform(0.25, 0.52) * 8760 / 1000.0, 1),
            "ppa_tariff_sar_per_mwh": tariff,
            "ppa_term_years": random.choice([15, 20, 25]),
            "commissioned_date": self._date_from_days(-random.randint(90, 5000)).isoformat(),
            "scada_system": random.choice(["Siemens SCADA", "Vestas Online", "GE Remote", "Nordex SCADA", "Custom SCADA"]),
            "staff_count": random.randint(8, 90),
            "visitor_center": random.choice([False, False, True]),
            "environmental_permit": f"ENV-{random.randint(100000, 999999)}",
            "rating": round(random.uniform(4.0, 4.9), 1),
            "currency": "SAR",
            "status": status or random.choice(["operational", "operational", "operational", "partial_outage", "curtailment", "maintenance", "construction"]),
            "notes": random.choice(["", "Coastal high-wind site", "Desert site", "Grid expansion planned", "Bird monitoring program"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wind Turbine")
    def generate_wind_turbine(self, farm=None, model=None, rated_mw=None, status=None, overrides=None):
        """Generates a wind turbine with model, rating, location, hours, condition and service dates.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``model`` (default ``None``): Optional model override.
        - ``rated_mw`` (default ``None``): Optional rated mw value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``turbine_id``, ``turbine_code``, ``farm_id``, ``farm_name``, ``model``, ``manufacturer``, ``rated_mw``, ``hub_height_m``, ``rotor_diameter_m``, ``swept_area_sqm``, ``tower_type``, ``latitude``, ``longitude``, ``location``, ``commissioned_date``, ``age_years``, ``total_operating_hours``, ``lifetime_energy_mwh``, ``cut_in_wind_speed_ms``, ``cut_out_wind_speed_ms``, ``last_service_date``, ``next_service_date``, ``condition``, ``farm``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wind Turbine |
        """
        farm = farm or self.generate_wind_farm()
        model = model or random.choice(farm.get("turbine_models", self.TURBINE_MODELS))
        rated = float(rated_mw) if rated_mw is not None else float(farm.get("rated_mw_per_turbine", 3.6) or 3.6)
        commissioned = self._now().date() - timedelta(days=random.randint(200, 5000))
        last_service = self._now().date() - timedelta(days=random.randint(10, 180))
        record = {
            "turbine_id": f"wft_{secrets.token_hex(4)}",
            "turbine_code": f"WTG-{random.randint(1, 999):03d}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "model": model,
            "manufacturer": model.split()[0] if model else random.choice(["Vestas", "Siemens", "GE", "Nordex", "Goldwind"]),
            "rated_mw": rated,
            "hub_height_m": int(farm.get("hub_height_m", 120) or 120),
            "rotor_diameter_m": int(farm.get("rotor_diameter_m", 140) or 140),
            "swept_area_sqm": round(3.14159 * (float(farm.get("rotor_diameter_m", 140) or 140) / 2.0) ** 2, 1),
            "tower_type": random.choice(["Tubular steel", "Hybrid", "Concrete", "Lattice"]),
            "latitude": round(random.uniform(16.0, 32.0), 5),
            "longitude": round(random.uniform(35.0, 55.0), 5),
            "location": random.choice(["North Ridge", "Coastal Plain", "Desert Flats", "Hill Top", "Valley Edge", "West Field"]),
            "commissioned_date": commissioned.isoformat(),
            "age_years": round((self._now().date() - commissioned).days / 365.0, 1),
            "total_operating_hours": random.randint(1000, 70000),
            "lifetime_energy_mwh": round(random.uniform(5000, 250000), 1),
            "cut_in_wind_speed_ms": 3.0,
            "cut_out_wind_speed_ms": round(random.uniform(22, 28), 1),
            "last_service_date": last_service.isoformat(),
            "next_service_date": (last_service + timedelta(days=random.choice([90, 180, 365]))).isoformat(),
            "condition": random.choice(["Excellent", "Good", "Good", "Fair", "Needs attention"]),
            "farm": farm,
            "status": status or random.choice(["operational", "operational", "operational", "operational", "maintenance", "derated", "fault", "offline"]),
            "notes": random.choice(["", "Coastal corrosion watch", "High performer", "New blades", "Sensor replaced"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wind Technician")
    def generate_wind_technician(self, farm=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a wind technician profile with certifications, specialty, shift, experience and rating.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``farm_id``, ``farm_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``shift``, ``crew``, ``languages``, ``turbines_serviced``, ``lifetime_services``, ``average_service_hours``, ``rating``, ``farm``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wind Technician |
        """
        farm = farm or self.generate_wind_farm()
        name = name or self._person()
        record = {
            "technician_id": f"wht_{secrets.token_hex(4)}",
            "technician_code": f"WTECH-{random.randint(10000, 99999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@windtech.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Blade Repair", "Gearbox", "Electrical", "SCADA", "Hydraulics", "Mechanical", "Rope Access", "High Voltage"]),
            "certifications": random.sample(["GWO Working at Height", "GWO First Aid", "GWO Manual Handling", "GWO Fire Awareness", "High Voltage Switching", "Rope Access Level 2", "Confined Space", "Electrical License"], k=random.randint(2, 5)),
            "experience_years": random.randint(1, 25),
            "shift": random.choice(["Day", "Evening", "Night", "Rotating", "On-call"]),
            "crew": random.choice(["Crew A", "Crew B", "Crew C", "Rope Team", "Electrical Team"]),
            "languages": random.sample(["Arabic", "English", "French", "Tagalog", "Urdu"], k=random.randint(1, 3)),
            "turbines_serviced": random.randint(10, 3000),
            "lifetime_services": random.randint(20, 2500),
            "average_service_hours": round(random.uniform(2.0, 9.0), 1),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "farm": farm,
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Rope access certified", "High-voltage specialist", "Trainer", "Night shift"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wind Production Report")
    def generate_wind_production_report(self, farm=None, turbine=None, report_date=None, wind_speed_ms=None, capacity_factor_percent=None, status=None, overrides=None):
        """Generates a daily production report with wind speed, capacity factor, output, availability and revenue.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``turbine`` (default ``None``): Optional turbine value; the default or a generated value is used when omitted.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).
        - ``wind_speed_ms`` (default ``None``): Optional wind speed ms value; the default or a generated value is used when omitted.
        - ``capacity_factor_percent`` (default ``None``): Optional capacity factor percent value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``farm_id``, ``farm_name``, ``turbine_id``, ``turbine_code``, ``date``, ``wind_speed_avg_ms``, ``wind_speed_max_ms``, ``wind_direction``, ``gust_ms``, ``air_temperature_c``, ``air_density_kg_m3``, ``capacity_factor_percent``, ``available_hours``, ``availability_percent``, ``output_mwh``, ``theoretical_mwh``, ``curtailed_mwh``, ``co2_avoided_tons``, ``tariff_sar_per_mwh``, ``revenue_sar``, ``grid_export_mwh``, ``farm``, ``turbine``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wind Production Report |
        """
        farm = farm or self.generate_wind_farm()
        turbine = turbine or self.generate_wind_turbine(farm=farm)
        day = date.fromisoformat(str(report_date)) if report_date else self._date_from_days(-random.randint(0, 30))
        wind = float(wind_speed_ms) if wind_speed_ms is not None else round(random.uniform(4.0, 14.0), 1)
        avail = round(random.uniform(88.0, 99.8), 1)
        default_cf = round(max(0.0, min(70.0, (wind - 2.0) * 6.2)) * (avail / 100.0), 1)
        cf = float(capacity_factor_percent) if capacity_factor_percent is not None else default_cf
        rated = float(turbine.get("rated_mw", 3.6) or 3.6)
        output_mwh = round(rated * 24.0 * cf / 100.0, 2)
        tariff = float(farm.get("ppa_tariff_sar_per_mwh", 130.0))
        revenue = round(output_mwh * tariff, 2)
        record = {
            "report_id": f"wfr_{secrets.token_hex(4)}",
            "report_code": f"PRD-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "turbine_id": turbine.get("turbine_id"),
            "turbine_code": turbine.get("turbine_code"),
            "date": day.isoformat(),
            "wind_speed_avg_ms": wind,
            "wind_speed_max_ms": round(wind + random.uniform(2, 9), 1),
            "wind_direction": random.choice(["North", "North-East", "North-West", "East", "South-East", "West"]),
            "gust_ms": round(wind + random.uniform(3, 12), 1),
            "air_temperature_c": random.randint(12, 42),
            "air_density_kg_m3": round(random.uniform(1.05, 1.25), 3),
            "capacity_factor_percent": cf,
            "available_hours": round(24.0 * avail / 100.0, 2),
            "availability_percent": avail,
            "output_mwh": output_mwh,
            "theoretical_mwh": round(rated * 24.0, 2),
            "curtailed_mwh": 0.0,
            "co2_avoided_tons": round(output_mwh * 0.62, 2),
            "tariff_sar_per_mwh": tariff,
            "revenue_sar": revenue,
            "grid_export_mwh": output_mwh,
            "farm": farm,
            "turbine": turbine,
            "currency": farm.get("currency", "SAR"),
            "status": status or random.choice(["preliminary", "validated", "validated", "validated", "flagged", "archived"]),
            "notes": random.choice(["", "High wind day", "Normal operation", "Minor curtailment", "Data reviewed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wind Maintenance")
    def generate_wind_maintenance(self, farm=None, turbine=None, technician=None, maintenance_type=None, start_date=None, duration_hours=None, status=None, overrides=None):
        """Generates a maintenance work order with downtime, cost, parts, lost generation and next due date.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``turbine`` (default ``None``): Optional turbine value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``work_order``, ``farm_id``, ``farm_name``, ``turbine_id``, ``turbine_code``, ``maintenance_type``, ``date``, ``technician_id``, ``technician_name``, ``duration_hours``, ``downtime_hours``, ``labor_rate``, ``labor_cost``, ``parts_cost``, ``total_cost``, ``parts_replaced``, ``lost_generation_mwh``, ``lost_revenue_sar``, ``next_due_date``, ``turbine_returned_to_service``, ``farm``, ``turbine``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wind Maintenance |
        """
        farm = farm or self.generate_wind_farm()
        turbine = turbine or self.generate_wind_turbine(farm=farm)
        technician = technician or self.generate_wind_technician(farm=farm)
        maintenance_type = maintenance_type or random.choice(self.MAINTENANCE_TYPES)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = float(duration_hours) if duration_hours is not None else round(random.uniform(2.0, 16.0), 1)
        labor_rate = round(random.uniform(180, 450), 2)
        parts = round(random.uniform(0, 12000), 2)
        rated = float(turbine.get("rated_mw", 3.6) or 3.6)
        lost_mwh = round(rated * duration * random.uniform(0.2, 0.5), 2)
        record = {
            "maintenance_id": f"wfm_{secrets.token_hex(4)}",
            "work_order": f"WO-WF-{random.randint(100000, 999999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "turbine_id": turbine.get("turbine_id"),
            "turbine_code": turbine.get("turbine_code"),
            "maintenance_type": maintenance_type,
            "date": day.isoformat(),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "duration_hours": duration,
            "downtime_hours": duration if random.choice([True, True, False]) else 0.0,
            "labor_rate": labor_rate,
            "labor_cost": round(duration * labor_rate, 2),
            "parts_cost": parts,
            "total_cost": round(duration * labor_rate + parts, 2),
            "parts_replaced": random.sample(["Gearbox oil", "Blade bolts", "Yaw motor", "Pitch battery", "Generator bearing", "Hydraulic seal", "Anemometer", "Filter set"], k=random.randint(0, 4)),
            "lost_generation_mwh": lost_mwh,
            "lost_revenue_sar": round(lost_mwh * float(farm.get("ppa_tariff_sar_per_mwh", 130.0)), 2),
            "next_due_date": (day + timedelta(days=random.choice([90, 180, 365]))).isoformat(),
            "turbine_returned_to_service": random.choice([True, True, False]),
            "farm": farm,
            "turbine": turbine,
            "technician": technician,
            "currency": farm.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "deferred", "on_hold"]),
            "notes": random.choice(["", "Rope team required", "Crane booked", "Gearbox inspected", "Returned to service"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wind Inspection")
    def generate_wind_inspection(self, farm=None, turbine=None, inspection_date=None, status=None, overrides=None):
        """Generates a turbine inspection with blade/gearbox scores, findings, result and next due date.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``turbine`` (default ``None``): Optional turbine value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``farm_id``, ``farm_name``, ``turbine_id``, ``turbine_code``, ``date``, ``inspection_type``, ``inspector_name``, ``blade_score``, ``gearbox_score``, ``tower_score``, ``overall_score``, ``findings_count``, ``findings``, ``drone_used``, ``rope_access_required``, ``photos_count``, ``result``, ``next_inspection_date``, ``farm``, ``turbine``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wind Inspection |
        """
        farm = farm or self.generate_wind_farm()
        turbine = turbine or self.generate_wind_turbine(farm=farm)
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        blade_score = random.randint(65, 100)
        gearbox_score = random.randint(70, 100)
        findings = random.randint(0, 6)
        score = round((blade_score + gearbox_score) / 2.0 - findings * 2, 1)
        record = {
            "inspection_id": f"wfi_{secrets.token_hex(4)}",
            "inspection_code": f"INSP-WT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "turbine_id": turbine.get("turbine_id"),
            "turbine_code": turbine.get("turbine_code"),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Annual", "Blade Rope Access", "Post-storm", "Gearbox Endoscope", "Drone Survey", "Commissioning"]),
            "inspector_name": self._person(),
            "blade_score": blade_score,
            "gearbox_score": gearbox_score,
            "tower_score": random.randint(75, 100),
            "overall_score": max(0.0, min(100.0, score)),
            "findings_count": findings,
            "findings": random.sample(["Leading edge erosion", "Gel coat crack", "Lightning damage", "Oil leak", "Corrosion", "Loose bolts", "Bird droppings", "Sensor fault"], k=min(findings, 8)),
            "drone_used": random.choice([True, True, False]),
            "rope_access_required": random.choice([True, False]),
            "photos_count": random.randint(5, 80),
            "result": "pass" if score >= 85 else ("conditional" if score >= 70 else "fail"),
            "next_inspection_date": (day + timedelta(days=random.choice([180, 365, 730]))).isoformat(),
            "farm": farm,
            "turbine": turbine,
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "conditional", "failed"]),
            "notes": random.choice(["", "Blade repair recommended", "Drone images saved", "No major findings", "Re-inspection in 30 days"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wind Power Agreement")
    def generate_wind_power_agreement(self, farm=None, buyer=None, tariff_sar_per_mwh=None, start_date=None, term_years=None, status=None, overrides=None):
        """Generates a wind power purchase agreement with tariff, term, guaranteed volume and annual value.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``buyer`` (default ``None``): Optional commodity buyer override.
        - ``tariff_sar_per_mwh`` (default ``None``): Optional tariff sar per mwh value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``term_years`` (default ``None``): Optional duration/value for term years; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``agreement_id``, ``agreement_number``, ``farm_id``, ``farm_name``, ``buyer_name``, ``buyer_contact``, ``start_date``, ``end_date``, ``term_years``, ``tariff_sar_per_mwh``, ``guaranteed_annual_mwh``, ``guaranteed_availability_percent``, ``annual_contract_value_sar``, ``total_contract_value_sar``, ``escalation_percent``, ``payment_frequency``, ``curtailment_compensation``, ``renewable_certificates``, ``grid_connection_point``, ``farm``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wind Power Agreement |
        """
        farm = farm or self.generate_wind_farm()
        buyer = buyer or random.choice(self.BUYERS)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        term = int(term_years) if term_years is not None else random.choice([10, 15, 20, 25])
        tariff = float(tariff_sar_per_mwh) if tariff_sar_per_mwh is not None else float(farm.get("ppa_tariff_sar_per_mwh", 130.0))
        annual_mwh = round(float(farm.get("total_capacity_mw", 100.0)) * random.uniform(2200, 4500), 1)
        annual_value = round(annual_mwh * tariff, 2)
        record = {
            "agreement_id": f"wfg_{secrets.token_hex(4)}",
            "agreement_number": f"PPA-{random.randint(100000, 999999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "buyer_name": buyer,
            "buyer_contact": self._person(),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=term * 365)).isoformat(),
            "term_years": term,
            "tariff_sar_per_mwh": tariff,
            "guaranteed_annual_mwh": annual_mwh,
            "guaranteed_availability_percent": round(random.uniform(90, 97), 1),
            "annual_contract_value_sar": annual_value,
            "total_contract_value_sar": round(annual_value * term, 2),
            "escalation_percent": round(random.uniform(0.0, 3.5), 2),
            "payment_frequency": random.choice(["Monthly", "Quarterly", "Semi-annual"]),
            "curtailment_compensation": random.choice(["Yes", "No", "Shared risk"]),
            "renewable_certificates": random.choice([True, True, False]),
            "grid_connection_point": random.choice(["Main Substation", "Grid Collector", "National Grid 380kV", "Regional 132kV"]),
            "farm": farm,
            "currency": farm.get("currency", "SAR"),
            "status": status or random.choice(["draft", "negotiation", "signed", "active", "active", "expired", "terminated"]),
            "notes": random.choice(["", "Indexed tariff", "Government-backed", "Includes RECs", "Renewal option included"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wind Incident")
    def generate_wind_incident(self, farm=None, turbine=None, incident_type=None, occurred_date=None, severity=None, status=None, overrides=None):
        """Generates a wind-farm incident with severity, downtime, lost generation and repair estimate.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``turbine`` (default ``None``): Optional turbine value; the default or a generated value is used when omitted.
        - ``incident_type`` (default ``None``): Optional incident type override.
        - ``occurred_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``incident_id``, ``incident_number``, ``farm_id``, ``farm_name``, ``turbine_id``, ``turbine_code``, ``incident_type``, ``severity``, ``date``, ``reported_by``, ``description``, ``downtime_hours``, ``lost_generation_mwh``, ``lost_revenue_sar``, ``repair_estimate_sar``, ``warranty_claim``, ``insurance_claim``, ``root_cause``, ``crane_required``, ``farm``, ``turbine``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wind Incident |
        """
        farm = farm or self.generate_wind_farm()
        turbine = turbine or self.generate_wind_turbine(farm=farm)
        incident_type = incident_type or random.choice(self.INCIDENT_TYPES)
        day = date.fromisoformat(str(occurred_date)) if occurred_date else self._date_from_days(-random.randint(0, 60))
        severity = severity or random.choice(["Minor", "Minor", "Moderate", "Major", "Critical"])
        downtime = round(random.uniform(1, 240), 1)
        lost_mwh = round(float(turbine.get("rated_mw", 3.6) or 3.6) * downtime * random.uniform(0.2, 0.45), 2)
        record = {
            "incident_id": f"wfx_{secrets.token_hex(4)}",
            "incident_number": f"INC-WF-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "turbine_id": turbine.get("turbine_id"),
            "turbine_code": turbine.get("turbine_code"),
            "incident_type": incident_type,
            "severity": severity,
            "date": day.isoformat(),
            "reported_by": self._person(),
            "description": random.choice(["Abnormal vibration detected", "Oil pressure low alarm", "Blade damage found during inspection", "Lightning strike on nacelle", "Generator overheating", "Grid protection trip"]),
            "downtime_hours": downtime,
            "lost_generation_mwh": lost_mwh,
            "lost_revenue_sar": round(lost_mwh * float(farm.get("ppa_tariff_sar_per_mwh", 130.0)), 2),
            "repair_estimate_sar": round(random.uniform(2000, 350000), 2),
            "warranty_claim": random.choice([True, True, False]),
            "insurance_claim": severity in ("Major", "Critical") and random.choice([True, False]),
            "root_cause": random.choice(["Lightning", "Fatigue", "Manufacturing defect", "Grid disturbance", "Maintenance error", "Extreme weather", "Unknown", "Under investigation"]),
            "crane_required": incident_type in ("Blade damage", "Gearbox fault", "Generator fault") and random.choice([True, False]),
            "farm": farm,
            "turbine": turbine,
            "currency": farm.get("currency", "SAR"),
            "status": status or random.choice(["reported", "investigating", "repairing", "resolved", "resolved", "closed"]),
            "notes": random.choice(["", "Safety team notified", "Insurance notified", "Repair crew dispatched", "Root cause report filed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wind Curtailment Event")
    def generate_wind_curtailment_event(self, farm=None, turbine=None, event_date=None, hours=None, reason=None, status=None, overrides=None):
        """Generates a curtailment event with hours, lost generation, compensation and grid status.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``turbine`` (default ``None``): Optional turbine value; the default or a generated value is used when omitted.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``curtailment_id``, ``event_code``, ``farm_id``, ``farm_name``, ``turbine_id``, ``turbine_code``, ``date``, ``start_time``, ``hours``, ``reason``, ``instruction_source``, ``lost_generation_mwh``, ``tariff_sar_per_mwh``, ``lost_revenue_sar``, ``compensation_sar``, ``compensated``, ``grid_frequency_hz``, ``renewable_energy_certificate_lost``, ``farm``, ``turbine``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wind Curtailment Event |
        """
        farm = farm or self.generate_wind_farm()
        turbine = turbine or self.generate_wind_turbine(farm=farm)
        day = date.fromisoformat(str(event_date)) if event_date else self._date_from_days(-random.randint(0, 30))
        duration = float(hours) if hours is not None else round(random.uniform(1, 12), 1)
        reason = reason or random.choice(["Grid constraint", "Low demand", "Transmission maintenance", "High wind shutdown", "Frequency response", "Emergency dispatch"])
        lost_mwh = round(float(turbine.get("rated_mw", 3.6) or 3.6) * duration * random.uniform(0.25, 0.55), 2)
        tariff = float(farm.get("ppa_tariff_sar_per_mwh", 130.0))
        compensation = round(lost_mwh * tariff * random.uniform(0.4, 1.0), 2)
        record = {
            "curtailment_id": f"wfc_{secrets.token_hex(4)}",
            "event_code": f"CURT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "farm_id": farm.get("farm_id"),
            "farm_name": farm.get("name"),
            "turbine_id": turbine.get("turbine_id"),
            "turbine_code": turbine.get("turbine_code"),
            "date": day.isoformat(),
            "start_time": random.choice(["00:00", "02:00", "06:00", "10:00", "14:00", "18:00"]),
            "hours": duration,
            "reason": reason,
            "instruction_source": random.choice(["Grid operator", "Market signal", "SCADA automatic", "Wind farm operator"]),
            "lost_generation_mwh": lost_mwh,
            "tariff_sar_per_mwh": tariff,
            "lost_revenue_sar": round(lost_mwh * tariff, 2),
            "compensation_sar": compensation,
            "compensated": compensation > 0 and random.choice([True, True, False]),
            "grid_frequency_hz": round(random.uniform(49.8, 50.2), 2),
            "renewable_energy_certificate_lost": random.choice([True, False]),
            "farm": farm,
            "turbine": turbine,
            "currency": farm.get("currency", "SAR"),
            "status": status or random.choice(["notified", "active", "completed", "completed", "claimed", "rejected"]),
            "notes": random.choice(["", "Peak wind period", "Compensation claim filed", "Grid constraint lifted", "No disruption to safety"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wind Farm Invoice")
    def generate_wind_farm_invoice(self, farm=None, agreement=None, production_report=None, maintenance=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled wind-farm invoice from power agreements, production, maintenance and fees.

        Arguments:
        - ``farm`` (default ``None``): Optional farm value; the default or a generated value is used when omitted.
        - ``agreement`` (default ``None``): Optional agreement value; the default or a generated value is used when omitted.
        - ``production_report`` (default ``None``): Optional production report value; the default or a generated value is used when omitted.
        - ``maintenance`` (default ``None``): Optional maintenance value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``farm_id``, ``farm_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``farm``, ``agreement``, ``production_report``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wind Farm Invoice |
        """
        farm = farm or self.generate_wind_farm()
        items = []
        if production_report:
            items.append({"description": f"Power supplied {production_report.get('report_code', '')} ({production_report.get('output_mwh', 0)} MWh)", "quantity": 1, "unit_price": float(production_report.get("revenue_sar", 0.0))})
        if agreement and not production_report:
            items.append({"description": f"PPA {agreement.get('agreement_number', '')} guaranteed capacity", "quantity": 1, "unit_price": float(agreement.get("annual_contract_value_sar", 0.0)) / 12.0})
        if maintenance:
            items.append({"description": f"Maintenance {maintenance.get('maintenance_type', '')}", "quantity": 1, "unit_price": float(maintenance.get("total_cost", 0.0))})
        if not items:
            items.append({"description": "Wind power supply", "quantity": 1, "unit_price": round(float(farm.get("ppa_tariff_sar_per_mwh", 130.0)) * 100.0, 2)})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 3, 5])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"wfi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-WF-{random.randint(100000, 999999)}",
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
            "due_date": (self._now().date() + timedelta(days=30)).isoformat(),
            "payment_method": random.choice(["Bank Transfer", "Letter of Credit", "Direct Debit", "Card"]),
            "farm": farm,
            "agreement": agreement,
            "production_report": production_report,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Monthly settlement", "Maintenance recharged", "PPA reference attached"]),
        }
        return self._merge_overrides(record, overrides)
