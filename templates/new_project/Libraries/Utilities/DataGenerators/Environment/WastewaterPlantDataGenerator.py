import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class WastewaterPlantDataGenerator:
    """
    Robot Framework library for wastewater-plant test data: plants, treatment
    lines, pump stations, influent samples, effluent tests, sludge batches,
    operators, maintenance, compliance reports and invoices.

    Generators are dynamic, derive removal efficiency, compliance results and
    costs from water-quality records and accept optional explicit arguments plus
    an ``overrides`` dictionary.

    Examples:
    | ${plant}= | Generate Wastewater Plant | city=Riyadh |
    | ${sample}= | Generate Wastewater Influent Sample | flow_m3_day=5000 |
    | ${effluent}= | Generate Wastewater Effluent Test | sample=${sample} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PROCESSES = ["Activated Sludge", "Extended Aeration", "Sequencing Batch Reactor", "Moving Bed Biofilm Reactor", "Membrane Bioreactor", "Trickling Filter", "Lagoon System", "Constructed Wetland", "Upflow Anaerobic Sludge Blanket"]
    WATER_TESTS = ["BOD", "COD", "TSS", "Ammonia", "Nitrate", "Total Nitrogen", "Total Phosphorus", "pH", "Temperature", "Dissolved Oxygen", "E. coli", "Turbidity", "Oil and Grease"]
    SLUDGE_DISPOSAL = ["Agricultural reuse", "Landfill", "Composting", "Incineration", "Drying beds", "Biogas digestion", "Land application"]
    EFFLUENT_STANDARDS = ["Saudi Class A", "Saudi Class B", "Saudi Class C", "Irrigation Reuse", "Industrial Reuse", "Environmental Discharge"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Industrial City", "Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Coastal Zone", "North District"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(WastewaterPlantDataGenerator.FIRST_NAMES)} {random.choice(WastewaterPlantDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Wastewater Treatment Processes")
    def get_wastewater_treatment_processes(self):
        """Returns supported wastewater treatment processes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Wastewater Treatment Processes |
        """
        return list(self.PROCESSES)

    @keyword("Get Wastewater Water Quality Tests")
    def get_wastewater_water_quality_tests(self):
        """Returns supported wastewater quality test parameters.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Wastewater Water Quality Tests |
        """
        return list(self.WATER_TESTS)

    @keyword("Generate Wastewater Plant")
    def generate_wastewater_plant(self, name=None, city=None, process=None, status=None, overrides=None):
        """Generates a wastewater treatment plant with capacity, process, service area, staff and compliance.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``process`` (default ``None``): Optional process value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``plant_id``, ``plant_code``, ``name``, ``plant_director``, ``operations_manager``, ``environmental_officer``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``treatment_process``, ``capacity_m3_day``, ``average_flow_m3_day``, ``peak_flow_m3_day``, ``service_population``, ``collection_network_km``, ``pump_stations_count``, ``treatment_lines_count``, ``lagoons_count``, ``effluent_standard``, ``reuse_irrigation_m3_day``, ``biogas_generation``, ``solar_powered``, ``odour_control``, ``scada_system``, ``lab_on_site``, ``sludge_disposal_method``, ``staff_count``, ``annual_operating_cost_sar``, ``energy_kwh_per_m3``, ``compliance_rate_percent``, ``rating``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wastewater Plant |
        """
        city = city or random.choice(self.CITIES)
        process = process or random.choice(self.PROCESSES)
        name = name or f"{city} Wastewater Treatment Plant"
        capacity = round(random.uniform(5000, 450000), 1)
        record = {
            "plant_id": f"wwp_{secrets.token_hex(4)}",
            "plant_code": f"WWTP-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "plant_director": self._person(),
            "operations_manager": self._person(),
            "environmental_officer": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Industrial Road', 'Treatment Road', 'Highway Road', 'Coastal Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"ops_{secrets.token_hex(3)}@wastewater.example.sa",
            "website": f"https://www.wwtp_{secrets.token_hex(2)}.example.sa",
            "treatment_process": process,
            "capacity_m3_day": capacity,
            "average_flow_m3_day": round(capacity * random.uniform(0.55, 0.9), 1),
            "peak_flow_m3_day": round(capacity * random.uniform(1.0, 1.35), 1),
            "service_population": int(capacity * random.uniform(0.8, 3.5)),
            "collection_network_km": round(random.uniform(20, 1500), 1),
            "pump_stations_count": random.randint(2, 80),
            "treatment_lines_count": random.randint(1, 8),
            "lagoons_count": random.randint(0, 20) if process == "Lagoon System" else 0,
            "effluent_standard": random.choice(self.EFFLUENT_STANDARDS),
            "reuse_irrigation_m3_day": round(capacity * random.uniform(0.1, 0.5), 1),
            "biogas_generation": random.choice([True, True, False]),
            "solar_powered": random.choice([True, True, False]),
            "odour_control": random.choice([True, True, False]),
            "scada_system": random.choice(["SCADA", "PLC", "Distributed Control", "Local Control"]),
            "lab_on_site": random.choice([True, True, False]),
            "sludge_disposal_method": random.choice(self.SLUDGE_DISPOSAL),
            "staff_count": random.randint(15, 350),
            "annual_operating_cost_sar": round(random.uniform(2000000, 90000000), 2),
            "energy_kwh_per_m3": round(random.uniform(0.25, 1.1), 2),
            "compliance_rate_percent": round(random.uniform(88, 100), 1),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "currency": "SAR",
            "status": status or random.choice(["operational", "operational", "operational", "upgrading", "maintenance", "storm_mode", "offline"]),
            "notes": random.choice(["", "Water reuse program", "Biogas energy recovery", "New MBR line", "Solar expansion planned"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wastewater Treatment Line")
    def generate_wastewater_treatment_line(self, plant=None, name=None, process=None, capacity_m3_day=None, status=None, overrides=None):
        """Generates a treatment line with process, capacity, tanks, pumps and current load.

        Arguments:
        - ``plant`` (default ``None``): Optional wastewater plant record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``process`` (default ``None``): Optional process value; the default or a generated value is used when omitted.
        - ``capacity_m3_day`` (default ``None``): Optional capacity m3 day value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``line_id``, ``line_code``, ``plant_id``, ``plant_name``, ``name``, ``treatment_process``, ``capacity_m3_day``, ``current_flow_m3_day``, ``load_percent``, ``aeration_tanks``, ``clarifiers``, ``pumps_count``, ``blowers_count``, ``membranes_installed``, ``biofilm_media``, ``average_flow_m3_h``, ``hydraulic_retention_hours``, ``sludge_age_days``, ``dissolved_oxygen_mg_l``, ``mlss_mg_l``, ``energy_kwh_per_m3``, ``last_service_date``, ``next_service_date``, ``plant``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wastewater Treatment Line |
        """
        plant = plant or self.generate_wastewater_plant()
        process = process or plant.get("treatment_process", random.choice(self.PROCESSES))
        name = name or f"Treatment Line {random.randint(1, 10)}"
        capacity = float(capacity_m3_day) if capacity_m3_day is not None else round(float(plant.get("capacity_m3_day", 20000.0)) / max(1, int(plant.get("treatment_lines_count", 2) or 2)), 1)
        load = round(capacity * random.uniform(0.45, 1.05), 1)
        record = {
            "line_id": f"wwl_{secrets.token_hex(4)}",
            "line_code": f"LINE-{random.randint(1, 99):02d}",
            "plant_id": plant.get("plant_id"),
            "plant_name": plant.get("name"),
            "name": name,
            "treatment_process": process,
            "capacity_m3_day": capacity,
            "current_flow_m3_day": load,
            "load_percent": round(load / max(0.01, capacity) * 100.0, 1),
            "aeration_tanks": random.randint(1, 8),
            "clarifiers": random.randint(1, 8),
            "pumps_count": random.randint(2, 16),
            "blowers_count": random.randint(1, 10),
            "membranes_installed": process == "Membrane Bioreactor",
            "biofilm_media": process == "Moving Bed Biofilm Reactor",
            "average_flow_m3_h": round(load / 24.0, 1),
            "hydraulic_retention_hours": round(random.uniform(4, 24), 1),
            "sludge_age_days": random.randint(5, 40),
            "dissolved_oxygen_mg_l": round(random.uniform(0.5, 4.0), 2),
            "mlss_mg_l": random.randint(1500, 6500),
            "energy_kwh_per_m3": round(random.uniform(0.2, 1.0), 2),
            "last_service_date": self._date_from_days(-random.randint(1, 90)).isoformat(),
            "next_service_date": self._date_from_days(random.randint(5, 90)).isoformat(),
            "plant": plant,
            "status": status or random.choice(["running", "running", "running", "standby", "maintenance", "overloaded", "offline"]),
            "notes": random.choice(["", "High nitrification", "New blowers", "Flow balancing", "Needs membrane cleaning"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wastewater Pump Station")
    def generate_wastewater_pump_station(self, plant=None, name=None, pumps_count=None, status=None, overrides=None):
        """Generates a pump station with pumps, capacity, head, wells, alarms and service dates.

        Arguments:
        - ``plant`` (default ``None``): Optional wastewater plant record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``pumps_count`` (default ``None``): Optional number of pumps items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``pump_station_id``, ``pump_station_code``, ``plant_id``, ``plant_name``, ``name``, ``city``, ``district``, ``location``, ``pumps_count``, ``duty_pumps``, ``standby_pumps``, ``capacity_m3_h``, ``head_m``, ``wet_well_volume_m3``, ``power_kw``, ``inlet_diameter_mm``, ``odour_control``, ``backup_generator``, ``scada_connected``, ``alarms_enabled``, ``last_service_date``, ``next_service_date``, ``average_utilisation_percent``, ``plant``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wastewater Pump Station |
        """
        plant = plant or self.generate_wastewater_plant()
        name = name or f"Pump Station {random.randint(1, 80)}"
        count = int(pumps_count) if pumps_count is not None else random.randint(1, 6)
        capacity = round(random.uniform(100, 8000), 1)
        record = {
            "pump_station_id": f"wwps_{secrets.token_hex(4)}",
            "pump_station_code": f"PS-{random.randint(1, 99):02d}",
            "plant_id": plant.get("plant_id"),
            "plant_name": plant.get("name"),
            "name": name,
            "city": plant.get("city"),
            "district": random.choice(self.DISTRICTS),
            "location": random.choice(["Roadside", "Park", "Industrial Area", "Residential", "Coastal", "Underground"]),
            "pumps_count": count,
            "duty_pumps": max(1, count - 1),
            "standby_pumps": 1 if count > 1 else 0,
            "capacity_m3_h": capacity,
            "head_m": round(random.uniform(8, 65), 1),
            "wet_well_volume_m3": round(capacity * random.uniform(0.05, 0.3), 1),
            "power_kw": round(capacity * random.uniform(0.02, 0.12), 1),
            "inlet_diameter_mm": random.choice([200, 250, 300, 400, 500, 600, 800]),
            "odour_control": random.choice([True, True, False]),
            "backup_generator": random.choice([True, True, False]),
            "scada_connected": True,
            "alarms_enabled": True,
            "last_service_date": self._date_from_days(-random.randint(1, 120)).isoformat(),
            "next_service_date": self._date_from_days(random.randint(5, 90)).isoformat(),
            "average_utilisation_percent": round(random.uniform(35, 95), 1),
            "plant": plant,
            "status": status or random.choice(["running", "running", "running", "standby", "maintenance", "alarm", "offline"]),
            "notes": random.choice(["", "New impeller", "High inflow", "Backup generator tested", "Remote monitoring active"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wastewater Influent Sample")
    def generate_wastewater_influent_sample(self, plant=None, line=None, sample_date=None, flow_m3_day=None, bod_mg_l=None, cod_mg_l=None, tss_mg_l=None, status=None, overrides=None):
        """Generates an influent sample with flow, BOD, COD, TSS, pH, temperature and load.

        Arguments:
        - ``plant`` (default ``None``): Optional wastewater plant record to link or reuse.
        - ``line`` (default ``None``): Optional treatment line record to link or reuse.
        - ``sample_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``flow_m3_day`` (default ``None``): Optional flow m3 day value; the default or a generated value is used when omitted.
        - ``bod_mg_l`` (default ``None``): Optional bod mg l value; the default or a generated value is used when omitted.
        - ``cod_mg_l`` (default ``None``): Optional cod mg l value; the default or a generated value is used when omitted.
        - ``tss_mg_l`` (default ``None``): Optional tss mg l value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``sample_id``, ``sample_code``, ``plant_id``, ``plant_name``, ``line_id``, ``line_code``, ``date``, ``sample_time``, ``flow_m3_day``, ``flow_m3_h``, ``bod_mg_l``, ``cod_mg_l``, ``tss_mg_l``, ``ammonia_mg_l``, ``total_nitrogen_mg_l``, ``total_phosphorus_mg_l``, ``ph``, ``temperature_c``, ``oil_grease_mg_l``, ``bod_load_kg_day``, ``cod_load_kg_day``, ``tss_load_kg_day``, ``sampled_by``, ``plant``, ``line``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wastewater Influent Sample |
        """
        plant = plant or self.generate_wastewater_plant()
        line = line or self.generate_wastewater_treatment_line(plant=plant)
        day = date.fromisoformat(str(sample_date)) if sample_date else self._date_from_days(0)
        flow = float(flow_m3_day) if flow_m3_day is not None else round(float(line.get("current_flow_m3_day", 5000.0)), 1)
        bod = float(bod_mg_l) if bod_mg_l is not None else round(random.uniform(180, 420), 1)
        cod = float(cod_mg_l) if cod_mg_l is not None else round(bod * random.uniform(1.8, 2.6), 1)
        tss = float(tss_mg_l) if tss_mg_l is not None else round(random.uniform(180, 500), 1)
        bod_load = round(flow * bod / 1000.0, 2)
        record = {
            "sample_id": f"wwin_{secrets.token_hex(4)}",
            "sample_code": f"INF-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "plant_id": plant.get("plant_id"),
            "plant_name": plant.get("name"),
            "line_id": line.get("line_id"),
            "line_code": line.get("line_code"),
            "date": day.isoformat(),
            "sample_time": random.choice(["06:00", "08:00", "10:00", "12:00", "14:00", "16:00", "18:00"]),
            "flow_m3_day": flow,
            "flow_m3_h": round(flow / 24.0, 2),
            "bod_mg_l": bod,
            "cod_mg_l": cod,
            "tss_mg_l": tss,
            "ammonia_mg_l": round(random.uniform(15, 65), 1),
            "total_nitrogen_mg_l": round(random.uniform(30, 95), 1),
            "total_phosphorus_mg_l": round(random.uniform(4, 18), 1),
            "ph": round(random.uniform(6.6, 8.1), 2),
            "temperature_c": round(random.uniform(16, 32), 1),
            "oil_grease_mg_l": round(random.uniform(5, 60), 1),
            "bod_load_kg_day": bod_load,
            "cod_load_kg_day": round(flow * cod / 1000.0, 2),
            "tss_load_kg_day": round(flow * tss / 1000.0, 2),
            "sampled_by": self._person(),
            "plant": plant,
            "line": line,
            "status": status or random.choice(["sampled", "sampled", "in_analysis", "approved", "approved", "flagged"]),
            "notes": random.choice(["", "Composite sample", "Grab sample", "Rain event", "High load recorded"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wastewater Effluent Test")
    def generate_wastewater_effluent_test(self, plant=None, sample=None, test_date=None, bod_mg_l=None, cod_mg_l=None, tss_mg_l=None, status=None, overrides=None):
        """Generates an effluent quality test with removal efficiencies, limits, pass/fail and result.

        Arguments:
        - ``plant`` (default ``None``): Optional wastewater plant record to link or reuse.
        - ``sample`` (default ``None``): Optional influent sample record to link or reuse.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``bod_mg_l`` (default ``None``): Optional bod mg l value; the default or a generated value is used when omitted.
        - ``cod_mg_l`` (default ``None``): Optional cod mg l value; the default or a generated value is used when omitted.
        - ``tss_mg_l`` (default ``None``): Optional tss mg l value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``plant_id``, ``plant_name``, ``sample_id``, ``sample_code``, ``date``, ``effluent_standard``, ``bod_mg_l``, ``bod_limit_mg_l``, ``cod_mg_l``, ``cod_limit_mg_l``, ``tss_mg_l``, ``tss_limit_mg_l``, ``ammonia_mg_l``, ``total_nitrogen_mg_l``, ``total_phosphorus_mg_l``, ``ph``, ``temperature_c``, ``dissolved_oxygen_mg_l``, ``turbidity_ntu``, ``e_coli_cfu_100ml``, ``bod_removal_percent``, ``passed``, ``result``, ``analyst_name``, ``plant``, ``sample``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wastewater Effluent Test |
        """
        plant = plant or self.generate_wastewater_plant()
        sample = sample or self.generate_wastewater_influent_sample(plant=plant)
        day = date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0)
        bod_limit = random.choice([10.0, 15.0, 20.0, 25.0])
        cod_limit = bod_limit * 3.0
        tss_limit = random.choice([10.0, 15.0, 20.0, 30.0])
        bod = float(bod_mg_l) if bod_mg_l is not None else round(bod_limit * random.uniform(0.55, 1.25), 1)
        cod = float(cod_mg_l) if cod_mg_l is not None else round(cod_limit * random.uniform(0.55, 1.25), 1)
        tss = float(tss_mg_l) if tss_mg_l is not None else round(tss_limit * random.uniform(0.55, 1.25), 1)
        passed = bod <= bod_limit and cod <= cod_limit and tss <= tss_limit
        in_bod = float(sample.get("bod_mg_l", 300.0) or 300.0)
        record = {
            "test_id": f"wwe_{secrets.token_hex(4)}",
            "test_code": f"EFF-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "plant_id": plant.get("plant_id"),
            "plant_name": plant.get("name"),
            "sample_id": sample.get("sample_id"),
            "sample_code": sample.get("sample_code"),
            "date": day.isoformat(),
            "effluent_standard": plant.get("effluent_standard"),
            "bod_mg_l": bod,
            "bod_limit_mg_l": bod_limit,
            "cod_mg_l": cod,
            "cod_limit_mg_l": cod_limit,
            "tss_mg_l": tss,
            "tss_limit_mg_l": tss_limit,
            "ammonia_mg_l": round(random.uniform(1, 15), 1),
            "total_nitrogen_mg_l": round(random.uniform(5, 35), 1),
            "total_phosphorus_mg_l": round(random.uniform(0.5, 8), 1),
            "ph": round(random.uniform(6.8, 8.0), 2),
            "temperature_c": round(random.uniform(18, 30), 1),
            "dissolved_oxygen_mg_l": round(random.uniform(4, 8.5), 1),
            "turbidity_ntu": round(random.uniform(0.5, 15), 1),
            "e_coli_cfu_100ml": random.randint(0, 800),
            "bod_removal_percent": round(max(0.0, (in_bod - bod) / max(0.01, in_bod) * 100.0), 1),
            "passed": passed,
            "result": "pass" if passed else "exceedance",
            "analyst_name": self._person(),
            "plant": plant,
            "sample": sample,
            "status": status or random.choice(["sampled", "in_analysis", "completed", "completed", "passed", "failed"]),
            "notes": random.choice(["", "Within limits", "Minor exceedance", "Re-test required", "Lab report approved"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wastewater Sludge Batch")
    def generate_wastewater_sludge_batch(self, plant=None, line=None, batch_date=None, volume_m3=None, status=None, overrides=None):
        """Generates a sludge batch with volume, dry solids, disposal method, transport and cost.

        Arguments:
        - ``plant`` (default ``None``): Optional wastewater plant record to link or reuse.
        - ``line`` (default ``None``): Optional treatment line record to link or reuse.
        - ``batch_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``volume_m3`` (default ``None``): Optional volume m3 value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_code``, ``plant_id``, ``plant_name``, ``line_id``, ``line_code``, ``date``, ``volume_m3``, ``dry_solids_percent``, ``dry_solids_tons``, ``volatile_solids_percent``, ``disposal_method``, ``dewatering_method``, ``transport_trucks``, ``transport_distance_km``, ``cost_per_ton``, ``disposal_cost``, ``transport_cost``, ``total_cost``, ``disposal_contractor``, ``lab_test_passed``, ``heavy_metals_within_limit``, ``plant``, ``line``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wastewater Sludge Batch |
        """
        plant = plant or self.generate_wastewater_plant()
        line = line or self.generate_wastewater_treatment_line(plant=plant)
        day = date.fromisoformat(str(batch_date)) if batch_date else self._date_from_days(0)
        volume = float(volume_m3) if volume_m3 is not None else round(random.uniform(5, 150), 1)
        dry_percent = round(random.uniform(1.5, 6.5), 2)
        dry_tons = round(volume * dry_percent / 100.0, 2)
        cost_per_ton = round(random.uniform(80, 450), 2)
        record = {
            "batch_id": f"wws_{secrets.token_hex(4)}",
            "batch_code": f"SLG-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "plant_id": plant.get("plant_id"),
            "plant_name": plant.get("name"),
            "line_id": line.get("line_id"),
            "line_code": line.get("line_code"),
            "date": day.isoformat(),
            "volume_m3": volume,
            "dry_solids_percent": dry_percent,
            "dry_solids_tons": dry_tons,
            "volatile_solids_percent": round(dry_percent * random.uniform(0.55, 0.85), 2),
            "disposal_method": plant.get("sludge_disposal_method", random.choice(self.SLUDGE_DISPOSAL)),
            "dewatering_method": random.choice(["Belt press", "Centrifuge", "Drying beds", "Filter press", "Screw press"]),
            "transport_trucks": max(1, int(volume / 25) + 1),
            "transport_distance_km": random.randint(5, 180),
            "cost_per_ton": cost_per_ton,
            "disposal_cost": round(dry_tons * cost_per_ton, 2),
            "transport_cost": round(volume * random.uniform(3, 18), 2),
            "total_cost": 0.0,
            "disposal_contractor": random.choice(["Green Waste Co", "Municipal Services", "Agri Reuse", "EcoSludge", "Local Contractor"]),
            "lab_test_passed": random.choice([True, True, False]),
            "heavy_metals_within_limit": random.choice([True, True, False]),
            "plant": plant,
            "line": line,
            "currency": plant.get("currency", "SAR"),
            "status": status or random.choice(["collected", "collected", "dewatering", "in_transit", "disposed", "disposed", "rejected"]),
            "notes": random.choice(["", "Soil amendment quality", "Truck dispatched", "Lab certificate attached", "Awaiting pickup"]),
        }
        record["total_cost"] = round(record["disposal_cost"] + record["transport_cost"], 2)
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wastewater Operator")
    def generate_wastewater_operator(self, plant=None, name=None, license_class=None, status=None, overrides=None):
        """Generates a wastewater operator with license, certifications, shift, experience and contact.

        Arguments:
        - ``plant`` (default ``None``): Optional wastewater plant record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``license_class`` (default ``None``): Optional license class value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``operator_id``, ``operator_code``, ``plant_id``, ``plant_name``, ``name``, ``phone``, ``email``, ``license_class``, ``license_number``, ``license_expiry``, ``certifications``, ``department``, ``shift``, ``experience_years``, ``languages``, ``samples_collected``, ``plant``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wastewater Operator |
        """
        plant = plant or self.generate_wastewater_plant()
        name = name or self._person()
        record = {
            "operator_id": f"wwo_{secrets.token_hex(4)}",
            "operator_code": f"OP-{random.randint(10000, 99999)}",
            "plant_id": plant.get("plant_id"),
            "plant_name": plant.get("name"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@wwoperator.example.sa",
            "license_class": license_class or random.choice(["Class 1 Wastewater Operator", "Class 2 Wastewater Operator", "Class 3 Wastewater Operator", "Class 4 Wastewater Operator", "Lab Analyst", "Maintenance Technician"]),
            "license_number": f"WWO-{random.randint(100000, 999999)}",
            "license_expiry": self._date_from_days(random.randint(30, 900)).isoformat(),
            "certifications": random.sample(["Confined Space", "Hazmat Handling", "First Aid", "SCADA", "Lab Safety", "Pump Maintenance", "Electrical Safety"], k=random.randint(1, 4)),
            "department": random.choice(["Operations", "Laboratory", "Maintenance", "Electrical", "Compliance"]),
            "shift": random.choice(["Morning", "Evening", "Night", "Rotating", "On-call"]),
            "experience_years": random.randint(1, 30),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog", "Hindi"], k=random.randint(1, 3)),
            "samples_collected": random.randint(20, 3500),
            "plant": plant,
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Lab certified", "Night shift", "SCADA operator", "Maintenance specialist"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wastewater Maintenance")
    def generate_wastewater_maintenance(self, plant=None, pump_station=None, maintenance_type=None, start_date=None, hours=None, status=None, overrides=None):
        """Generates maintenance with equipment, downtime, labor, parts, cost and next service date.

        Arguments:
        - ``plant`` (default ``None``): Optional wastewater plant record to link or reuse.
        - ``pump_station`` (default ``None``): Optional pump station record to link or reuse.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``work_order``, ``plant_id``, ``plant_name``, ``pump_station_id``, ``pump_station_name``, ``maintenance_type``, ``date``, ``technician_name``, ``downtime_hours``, ``labor_rate``, ``labor_cost``, ``parts_cost``, ``total_cost``, ``parts_replaced``, ``flow_reduced``, ``next_service_date``, ``equipment_returned_to_service``, ``plant``, ``pump_station``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wastewater Maintenance |
        """
        plant = plant or self.generate_wastewater_plant()
        pump_station = pump_station or self.generate_wastewater_pump_station(plant=plant)
        maintenance_type = maintenance_type or random.choice(["Pump overhaul", "Impeller replacement", "Motor rewinding", "Blower service", "Valve repair", "Sensor calibration", "Membrane cleaning", "Electrical inspection", "Pipe repair"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = float(hours) if hours is not None else round(random.uniform(1.5, 24.0), 1)
        labor_rate = round(random.uniform(90, 320), 2)
        parts = round(random.uniform(0, 28000), 2)
        record = {
            "maintenance_id": f"wwm_{secrets.token_hex(4)}",
            "work_order": f"WO-WWTP-{random.randint(100000, 999999)}",
            "plant_id": plant.get("plant_id"),
            "plant_name": plant.get("name"),
            "pump_station_id": pump_station.get("pump_station_id"),
            "pump_station_name": pump_station.get("name"),
            "maintenance_type": maintenance_type,
            "date": day.isoformat(),
            "technician_name": self._person(),
            "downtime_hours": duration,
            "labor_rate": labor_rate,
            "labor_cost": round(duration * labor_rate, 2),
            "parts_cost": parts,
            "total_cost": round(duration * labor_rate + parts, 2),
            "parts_replaced": random.sample(["Impeller", "Mechanical seal", "Bearing", "Motor", "Valve", "Sensor", "Membrane module", "Blower belt"], k=random.randint(0, 4)),
            "flow_reduced": random.choice([True, True, False]),
            "next_service_date": (day + timedelta(days=random.choice([30, 60, 90, 180]))).isoformat(),
            "equipment_returned_to_service": random.choice([True, True, False]),
            "plant": plant,
            "pump_station": pump_station,
            "currency": plant.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "deferred", "on_hold"]),
            "notes": random.choice(["", "Spare parts ordered", "Overnight work", "Flow bypass used", "Test run passed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wastewater Compliance Report")
    def generate_wastewater_compliance_report(self, plant=None, report_date=None, samples_count=None, exceedances=None, status=None, overrides=None):
        """Generates a compliance report with sample counts, exceedances, compliance percent and status.

        Arguments:
        - ``plant`` (default ``None``): Optional wastewater plant record to link or reuse.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).
        - ``samples_count`` (default ``None``): Optional number of samples items; randomized when omitted.
        - ``exceedances`` (default ``None``): Optional exceedances value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``plant_id``, ``plant_name``, ``date``, ``period``, ``samples_count``, ``exceedances``, ``compliance_percent``, ``bod_limit_exceedances``, ``tss_limit_exceedances``, ``ammonia_limit_exceedances``, ``effluent_volume_m3``, ``reuse_volume_m3``, ``energy_consumed_kwh``, ``status_result``, ``submitted_to_authority``, ``corrective_plan``, ``prepared_by``, ``plant``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wastewater Compliance Report |
        """
        plant = plant or self.generate_wastewater_plant()
        day = date.fromisoformat(str(report_date)) if report_date else self._date_from_days(-random.randint(0, 30))
        count = int(samples_count) if samples_count is not None else random.randint(20, 400)
        exceed = int(exceedances) if exceedances is not None else random.randint(0, max(1, count // 25))
        compliance = round(max(0.0, (count - exceed) / count * 100.0), 2)
        record = {
            "report_id": f"wwc_{secrets.token_hex(4)}",
            "report_code": f"COMP-{day.strftime('%Y%m')}-{random.randint(100, 999)}",
            "plant_id": plant.get("plant_id"),
            "plant_name": plant.get("name"),
            "date": day.isoformat(),
            "period": random.choice(["Monthly", "Quarterly", "Annual", "Weekly"]),
            "samples_count": count,
            "exceedances": exceed,
            "compliance_percent": compliance,
            "bod_limit_exceedances": random.randint(0, exceed),
            "tss_limit_exceedances": random.randint(0, exceed),
            "ammonia_limit_exceedances": random.randint(0, exceed),
            "effluent_volume_m3": round(float(plant.get("average_flow_m3_day", 20000.0)) * random.randint(28, 31), 1),
            "reuse_volume_m3": round(float(plant.get("reuse_irrigation_m3_day", 3000.0)) * random.randint(28, 31), 1),
            "energy_consumed_kwh": round(float(plant.get("average_flow_m3_day", 20000.0)) * random.randint(28, 31) * float(plant.get("energy_kwh_per_m3", 0.6)), 1),
            "status_result": "compliant" if compliance >= 95 else "non_compliant",
            "submitted_to_authority": random.choice([True, True, False]),
            "corrective_plan": exceed > 0 and random.choice([True, False]),
            "prepared_by": self._person(),
            "plant": plant,
            "status": status or random.choice(["draft", "in_review", "submitted", "submitted", "approved", "rejected"]),
            "notes": random.choice(["", "All limits met", "Minor exceedance reported", "Corrective actions underway", "Authority acknowledged"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Wastewater Plant Invoice")
    def generate_wastewater_plant_invoice(self, plant=None, sludge_batch=None, maintenance=None, lab_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled plant invoice from sludge disposal, maintenance and lab fees.

        Arguments:
        - ``plant`` (default ``None``): Optional wastewater plant record to link or reuse.
        - ``sludge_batch`` (default ``None``): Optional sludge batch value; the default or a generated value is used when omitted.
        - ``maintenance`` (default ``None``): Optional maintenance value; the default or a generated value is used when omitted.
        - ``lab_fee`` (default ``None``): Optional lab fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``plant_id``, ``plant_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``plant``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Wastewater Plant Invoice |
        """
        plant = plant or self.generate_wastewater_plant()
        items = []
        if sludge_batch:
            items.append({"description": f"Sludge disposal ({sludge_batch.get('dry_solids_tons', 0)} dry tons)", "quantity": 1, "unit_price": float(sludge_batch.get("disposal_cost", 0.0))})
            if float(sludge_batch.get("transport_cost", 0.0) or 0.0) > 0:
                items.append({"description": "Sludge transport", "quantity": 1, "unit_price": float(sludge_batch.get("transport_cost", 0.0))})
        if maintenance:
            items.append({"description": f"{maintenance.get('maintenance_type', 'Maintenance')}", "quantity": 1, "unit_price": float(maintenance.get("total_cost", 0.0))})
        if lab_fee is not None:
            items.append({"description": "Laboratory analysis fee", "quantity": 1, "unit_price": float(lab_fee)})
        if not items:
            items.append({"description": "Wastewater treatment service", "quantity": 1, "unit_price": round(float(plant.get("average_flow_m3_day", 20000.0)) * 0.5, 2)})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"wwi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-WWTP-{random.randint(100000, 999999)}",
            "plant_id": plant.get("plant_id"),
            "plant_name": plant.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": plant.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=30)).isoformat(),
            "payment_method": random.choice(["Bank Transfer", "Government Account", "Card", "Credit Terms"]),
            "plant": plant,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Sludge disposal included", "Maintenance recharge", "Lab analysis attached"]),
        }
        return self._merge_overrides(record, overrides)
