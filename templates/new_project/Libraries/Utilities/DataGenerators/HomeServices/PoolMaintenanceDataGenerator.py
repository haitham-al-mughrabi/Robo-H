import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PoolMaintenanceDataGenerator:
    """
    Robot Framework library for swimming-pool maintenance test data: pools,
    chemical readings, service visits, equipment, repairs and service plans.

    Examples:
    | ${pool}= | Generate Swimming Pool | pool_type="Residential" |
    | ${reading}= | Generate Pool Chemical Reading | pool=${pool} |
    | ${visit}= | Generate Pool Service Visit | pool=${pool} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    POOL_TYPES = ["Residential", "Villa", "Hotel", "Community", "Olympic", "Apartment", "School", "Health Club", "Water Park", "Infinity Pool", "Kids Pool", "Lap Pool"]
    SURFACE_TYPES = ["Plaster", "Tile", "Pebble", "Fiberglass", "Vinyl Liner", "Concrete", "Quartz"]
    FILTRATION_TYPES = ["Sand Filter", "Cartridge Filter", "Diatomaceous Earth", "Glass Media", "Zeolite", "Robotic Cleaner Only"]
    SANITIZATION = ["Chlorine", "Salt Water Generator", "Bromine", "Ozone", "UV + Chlorine", "Magnesium", "Copper/Silver Ionization"]
    CHEMICAL_TEST_STATUSES = ["balanced", "balanced", "low_chlorine", "high_chlorine", "low_ph", "high_ph", "high_alkalinity", "low_alkalinity", "high_stabilizer", "high_cyanuric", "turbid", "needs_shock"]
    VISIT_TYPES = ["Weekly Service", "Bi-Weekly Service", "Chemical Check", "Cleaning", "Equipment Inspection", "Repair Visit", "Filter Backwash", "Opening", "Closing", "Emergency Callout"]
    EQUIPMENT_TYPES = ["Pool Pump", "Filter", "Chlorinator", "Salt Cell", "Heat Pump", "Heater", "Lights", "Robotic Cleaner", "Skimmer", "Control Panel", "UV System", "Ozone Generator"]
    ISSUES = ["Cloudy water", "Algae bloom", "Low water level", "Pump noise", "Filter pressure high", "Leak at pump", "Heater not working", "Light not working", "Chlorinator fault", "Skimmer blocked", "Broken tile", "Loose ladder"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    COMPANIES = ["Blue Pool Care", "Clear Water Services", "Saudi Pool Maintenance", "Aqua Pro", "Crystal Pools", "Gulf Pool Tech"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PoolMaintenanceDataGenerator.FIRST_NAMES)} {random.choice(PoolMaintenanceDataGenerator.LAST_NAMES)}"

    @keyword("Get Pool Types")
    def get_pool_types(self):
        """Returns supported pool types.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Pool Types |
        """
        return list(self.POOL_TYPES)

    @keyword("Get Pool Sanitization Types")
    def get_pool_sanitization_types(self):
        """Returns supported pool sanitization systems.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Pool Sanitization Types |
        """
        return list(self.SANITIZATION)

    @keyword("Generate Swimming Pool")
    def generate_swimming_pool(self, name=None, pool_type=None, customer_name=None, city=None, volume_liters=None, status=None):
        """Generates a swimming pool with dimensions, volume, equipment, sanitation and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``pool_type`` (default ``None``): Optional pool type override.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``volume_liters`` (default ``None``): Optional pool volume in litres; computed from dimensions when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``pool_id``, ``pool_code``, ``name``, ``pool_type``, ``customer_name``, ``customer_phone``, ``city``, ``address``, ``length_m``, ``width_m``, ``average_depth_m``, ``max_depth_m``, ``volume_liters``, ``volume_m3``, ``surface_type``, ``surface_color``, ``sanitization``, ``filtration_type``, ``filter_capacity_m3h``, ``pump_model``, ``pump_hp``, ``pump_count``, ``heater``, ``heater_type``, ``heat_pump``, ``lights_count``, ``light_type``, ``salt_system``, ``features``, ``cover_type``, ``gps_latitude``, ``gps_longitude``, ``install_year``, ``last_renovation_year``, ``water_source``, ``service_plan``, ``service_company``, ``technician_name``, ``current_water_status``, ``last_service_date``, ``next_service_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swimming Pool |
        """
        pool_type = pool_type or random.choice(self.POOL_TYPES)
        if pool_type not in self.POOL_TYPES:
            pool_type = "Residential"
        customer_name = customer_name or self._person()
        city = city or random.choice(self.CITIES)
        length = round(random.uniform(3, 50), 1)
        width = round(random.uniform(2, 25), 1)
        avg_depth = round(random.uniform(0.8, 3.0), 1)
        computed_volume = int(length * width * avg_depth * 1000)
        volume = int(volume_liters) if volume_liters is not None else computed_volume
        return {
            "pool_id": f"pool_{secrets.token_hex(4)}",
            "pool_code": f"PL-{city[:3].upper()}-{random.randint(100, 999)}",
            "name": name or f"{customer_name.split()[0]} {random.choice(['Villa', 'Garden', 'Rooftop', 'Main', 'Family', 'Resort'])} Pool",
            "pool_type": pool_type,
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "length_m": length,
            "width_m": width,
            "average_depth_m": avg_depth,
            "max_depth_m": round(avg_depth + random.uniform(0.2, 1.2), 1),
            "volume_liters": volume,
            "volume_m3": round(volume / 1000.0, 1),
            "surface_type": random.choice(self.SURFACE_TYPES),
            "surface_color": random.choice(["Blue", "Light Blue", "White", "Grey", "Turquoise", "Dark Blue", "Green"]),
            "sanitization": random.choice(self.SANITIZATION),
            "filtration_type": random.choice(self.FILTRATION_TYPES),
            "filter_capacity_m3h": random.randint(5, 120),
            "pump_model": random.choice(["Pentair SuperFlo", "Hayward MaxFlo", "AstralPool", "Waterway", "Local Pump"]),
            "pump_hp": random.choice([0.75, 1.0, 1.5, 2.0, 3.0]),
            "pump_count": random.choice([1, 1, 2]),
            "heater": random.choice([False, False, True]),
            "heater_type": random.choice(["Electric", "Heat Pump", "Gas", "Solar"]) if random.random() < 0.5 else None,
            "heat_pump": random.choice([False, True]),
            "lights_count": random.randint(0, 8),
            "light_type": random.choice(["LED White", "LED RGB", "Halogen", "Fiber Optic"]) if random.random() < 0.8 else None,
            "salt_system": "Salt" in random.choice(self.SANITIZATION) if False else False,
            "features": random.sample(["Jacuzzi/Spa", "Waterfall", "Fountain", "Slide", "Swim-up bar", "Sun shelf", "Infinity edge", "Pool cover", "Automatic cleaner", "Deck shower"], k=random.randint(1, 4)),
            "cover_type": random.choice(["None", "Automatic", "Manual roller", "Thermal blanket", "Solar cover", "Safety net"]),
            "gps_latitude": round(random.uniform(18.0, 31.0), 5),
            "gps_longitude": round(random.uniform(35.0, 50.0), 5),
            "install_year": random.randint(2005, 2025),
            "last_renovation_year": random.choice([None, 2018, 2020, 2022, 2023, 2024]),
            "water_source": random.choice(["Municipal", "Tanker", "Well", "Recycled"]),
            "service_plan": random.choice(["None", "Weekly", "Bi-Weekly", "Monthly", "Chemical Only", "Full Service"]),
            "service_company": random.choice(self.COMPANIES),
            "technician_name": self._person(),
            "current_water_status": random.choice(["clear", "clear", "slightly_cloudy", "cloudy", "green", "needs_vacuum"]),
            "last_service_date": (date.today() - timedelta(days=random.randint(0, 14))).isoformat(),
            "next_service_date": (date.today() + timedelta(days=random.randint(1, 14))).isoformat(),
            "status": status or random.choice(["active", "active", "active", "needs_service", "equipment_issue", "closed_for_season", "under_renovation"]),
            "notes": random.choice(["", "Salt system requires monthly check", "Heater used in winter", "Children use daily", "Cover broken - replace"]),
        }

    @keyword("Generate Pool Equipment")
    def generate_pool_equipment(self, pool=None, equipment_type=None, install_year=None, status=None):
        """Generates a pool equipment record with model, serial, warranty, runtime and status.

        Arguments:
        - ``pool`` (default ``None``): Optional swimming pool dictionary used to link fields.
        - ``equipment_type`` (default ``None``): Optional equipment type override.
        - ``install_year`` (default ``None``): Optional equipment installation year.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``equipment_id``, ``equipment_code``, ``pool_id``, ``pool_name``, ``customer_name``, ``city``, ``equipment_type``, ``brand``, ``model``, ``serial_number``, ``capacity``, ``install_date``, ``warranty_end``, ``warranty_active``, ``supplier``, ``cost``, ``currency``, ``expected_life_years``, ``running_hours``, ``daily_runtime_hours``, ``energy_rating``, ``power_watts``, ``last_service_date``, ``next_service_due``, ``condition``, ``noise_level``, ``leak_detected``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pool Equipment |
        """
        pool = pool or self.generate_swimming_pool()
        equipment_type = equipment_type or random.choice(self.EQUIPMENT_TYPES)
        if equipment_type not in self.EQUIPMENT_TYPES:
            equipment_type = random.choice(self.EQUIPMENT_TYPES)
        install = int(install_year) if install_year is not None else random.randint(max(2005, int(pool.get("install_year", 2010))), 2026)
        warranty_years = random.choice([1, 2, 3, 5, 7])
        warranty_end = date.today().replace(year=min(2035, install + warranty_years))
        return {
            "equipment_id": f"peq_{secrets.token_hex(4)}",
            "equipment_code": f"EQ-{random.randint(1000, 9999)}",
            "pool_id": pool.get("pool_id"),
            "pool_name": pool.get("name"),
            "customer_name": pool.get("customer_name"),
            "city": pool.get("city"),
            "equipment_type": equipment_type,
            "brand": random.choice(["Pentair", "Hayward", "Jandy", "AstralPool", "Fluidra", "Waterway", "Emaux", "Davey"]),
            "model": f"{equipment_type.split()[0]}-{random.randint(100, 9999)}",
            "serial_number": f"SN-{secrets.token_hex(4).upper()}",
            "capacity": random.choice(["1 HP", "1.5 HP", "2 HP", "3 HP", "50 m3/h", "75 m3/h", "100 m3/h", "45,000 BTU", "100,000 BTU", "24W", "50W"]),
            "install_date": date.today().replace(year=install).isoformat(),
            "warranty_end": warranty_end.isoformat(),
            "warranty_active": warranty_end >= date.today(),
            "supplier": random.choice(["Saudi Pool Supplies", "Gulf Aqua Equipment", "Al Noor Pool Tech", "Direct Import", "Local Dealer"]),
            "cost": round(random.uniform(500, 45000), 2),
            "currency": "SAR",
            "expected_life_years": random.choice([5, 7, 10, 12, 15]),
            "running_hours": random.randint(50, 15000),
            "daily_runtime_hours": random.choice([4, 6, 8, 10, 12]),
            "energy_rating": random.choice(["A", "A", "B", "C", "D"]),
            "power_watts": random.randint(50, 3500),
            "last_service_date": (date.today() - timedelta(days=random.randint(1, 180))).isoformat(),
            "next_service_due": (date.today() + timedelta(days=random.randint(1, 90))).isoformat(),
            "condition": random.choice(["excellent", "good", "good", "fair", "poor", "needs_replacement"]),
            "noise_level": random.choice(["quiet", "normal", "loud"]),
            "leak_detected": random.choice([False, False, False, True]),
            "status": status or random.choice(["operational", "operational", "operational", "needs_service", "fault", "replaced", "in_storage"]),
            "notes": random.choice(["", "Replaced seal in 2024", "Extended warranty purchased", "Runs at night", "Backup pump available"]),
        }

    @keyword("Generate Pool Chemical Reading")
    def generate_pool_chemical_reading(self, pool=None, reading_time=None, status=None):
        """Generates a pool chemical reading with pH, chlorine, alkalinity, stabilizer and alerts.

        Arguments:
        - ``pool`` (default ``None``): Optional swimming pool dictionary used to link fields.
        - ``reading_time`` (default ``None``): Optional reading date/time override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``reading_id``, ``pool_id``, ``pool_code``, ``pool_name``, ``customer_name``, ``city``, ``reading_date``, ``reading_time``, ``sampled_by``, ``test_method``, ``free_chlorine_ppm``, ``total_chlorine_ppm``, ``combined_chlorine_ppm``, ``ph``, ``total_alkalinity_ppm``, ``cyanuric_acid_ppm``, ``calcium_hardness_ppm``, ``salt_ppm``, ``water_temperature_c``, ``water_level_cm``, ``clarity``, ``ideal_ranges``, ``alerts``, ``alert_count``, ``chemicals_needed``, ``correction_notes``, ``status``.

        Example:
        | ${result}= | Generate Pool Chemical Reading |
        """
        pool = pool or self.generate_swimming_pool()
        reading_date = date.today() - timedelta(days=random.randint(0, 5)) if reading_time is None else date.fromisoformat(str(reading_time)[:10])
        free_chlorine = round(random.uniform(0.2, 6.0), 2)
        ph = round(random.uniform(6.8, 8.6), 2)
        total_chlorine = round(free_chlorine + random.uniform(0, 1.5), 2)
        alkalinity = random.randint(40, 180)
        cyanuric = random.randint(10, 120)
        hardness = random.randint(100, 500)
        salt = random.randint(1500, 4200) if "Salt" in str(pool.get("sanitization", "")) else None
        alerts = []
        if free_chlorine < 1.0:
            alerts.append("Low free chlorine")
        if free_chlorine > 4.0:
            alerts.append("High free chlorine")
        if ph < 7.2:
            alerts.append("Low pH")
        if ph > 7.8:
            alerts.append("High pH")
        if alkalinity < 60:
            alerts.append("Low alkalinity")
        if alkalinity > 150:
            alerts.append("High alkalinity")
        if cyanuric > 80:
            alerts.append("High stabilizer")
        if pool.get("current_water_status") in ("cloudy", "green"):
            alerts.append("Water clarity issue")
        status_value = "balanced" if not alerts else random.choice(["needs_adjustment", "needs_shock", "needs_partial_drain", "urgent"])
        return {
            "reading_id": f"pchm_{secrets.token_hex(4)}",
            "pool_id": pool.get("pool_id"),
            "pool_code": pool.get("pool_code"),
            "pool_name": pool.get("name"),
            "customer_name": pool.get("customer_name"),
            "city": pool.get("city"),
            "reading_date": reading_date.isoformat(),
            "reading_time": random.choice(["07:00", "08:00", "09:00", "10:00", "16:00", "17:00"]),
            "sampled_by": self._person(),
            "test_method": random.choice(["Photometer", "Test Strips", "Liquid Reagent", "Digital Probe", "Pool Store Lab"]),
            "free_chlorine_ppm": free_chlorine,
            "total_chlorine_ppm": total_chlorine,
            "combined_chlorine_ppm": round(max(0, total_chlorine - free_chlorine), 2),
            "ph": ph,
            "total_alkalinity_ppm": alkalinity,
            "cyanuric_acid_ppm": cyanuric,
            "calcium_hardness_ppm": hardness,
            "salt_ppm": salt,
            "water_temperature_c": round(random.uniform(20.0, 34.0), 1),
            "water_level_cm": random.choice(["low", "normal", "normal", "high"]),
            "clarity": random.choice(["clear", "clear", "clear", "slightly_cloudy", "cloudy", "green"]),
            "ideal_ranges": {"free_chlorine": "1.0-4.0 ppm", "ph": "7.2-7.8", "alkalinity": "60-150 ppm", "cyanuric_acid": "30-80 ppm", "calcium_hardness": "200-400 ppm"},
            "alerts": alerts,
            "alert_count": len(alerts),
            "chemicals_needed": random.sample(["Chlorine shock", "Muriatic acid", "Sodium bicarbonate", "Calcium chloride", "Cyanuric acid", "Salt", "Algaecide", "Clarifier", "pH reducer", "pH increaser"], k=min(3, max(1, len(alerts)))),
            "correction_notes": random.choice(["", "Add acid slowly near return jets", "Broadcast chlorine at sunset", "Retest after 4 hours", "Backwash filter before treatment"]),
            "status": status or (status_value if alerts else random.choice(["balanced", "balanced", "balanced", "good"])),
        }

    @keyword("Generate Pool Service Visit")
    def generate_pool_service_visit(self, pool=None, technician_name=None, service_type=None, days_from_now=None, status=None):
        """Generates a pool service visit with tasks, readings, work performed, cost and status.

        Arguments:
        - ``pool`` (default ``None``): Optional swimming pool dictionary used to link fields.
        - ``technician_name`` (default ``None``): Optional technician name override.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_number``, ``pool_id``, ``pool_name``, ``customer_name``, ``city``, ``service_type``, ``visit_date``, ``start_time``, ``duration_minutes``, ``technician_name``, ``technician_phone``, ``service_company``, ``tasks``, ``chemical_reading_id``, ``chemical_summary``, ``chemicals_added``, ``water_replaced_percent``, ``filter_pressure_before_bar``, ``filter_pressure_after_bar``, ``issues_found``, ``repairs_needed``, ``recommended_repairs``, ``photos_count``, ``water_clarity_after``, ``visit_cost``, ``chemicals_cost``, ``labor_cost``, ``covered_by_plan``, ``currency``, ``payment_status``, ``next_visit_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pool Service Visit |
        """
        pool = pool or self.generate_swimming_pool()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-7, 0, 0, 1, 2, 3, 5, 7]))
        service_type = service_type or random.choice(self.VISIT_TYPES)
        if service_type not in self.VISIT_TYPES:
            service_type = "Weekly Service"
        duration = random.choice([20, 30, 45, 60, 90, 120])
        reading = self.generate_pool_chemical_reading(pool=pool)
        return {
            "visit_id": f"psv_{secrets.token_hex(4)}",
            "visit_number": f"PV-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "pool_id": pool.get("pool_id"),
            "pool_name": pool.get("name"),
            "customer_name": pool.get("customer_name"),
            "city": pool.get("city"),
            "service_type": service_type,
            "visit_date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "10:00", "14:00", "15:00", "16:00"]),
            "duration_minutes": duration,
            "technician_name": technician_name or pool.get("technician_name") or self._person(),
            "technician_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "service_company": pool.get("service_company", random.choice(self.COMPANIES)),
            "tasks": random.sample(["Skim surface", "Brush walls", "Vacuum floor", "Empty skimmer baskets", "Empty pump basket", "Backwash filter", "Clean filter", "Test chemicals", "Add chemicals", "Clean waterline tile", "Inspect equipment", "Skim leaves", "Check water level"], k=random.randint(3, 7)),
            "chemical_reading_id": reading.get("reading_id"),
            "chemical_summary": {"free_chlorine": reading["free_chlorine_ppm"], "ph": reading["ph"], "alkalinity": reading["total_alkalinity_ppm"], "status": reading["status"]},
            "chemicals_added": random.sample(["Chlorine shock", "Liquid chlorine", "Muriatic acid", "Baking soda", "Algaecide", "Clarifier", "Calcium chloride", "Stabilizer", "Salt"], k=random.randint(0, 3)),
            "water_replaced_percent": random.choice([0, 0, 0, 10, 25, 50, 100]),
            "filter_pressure_before_bar": round(random.uniform(0.8, 2.2), 2),
            "filter_pressure_after_bar": round(random.uniform(0.6, 1.5), 2),
            "issues_found": random.sample([i for i in self.ISSUES] + ["None"], k=min(len([i for i in self.ISSUES] + ["None"]), random.randint(1, 2))),
            "repairs_needed": random.choice([False, False, False, True]),
            "recommended_repairs": random.sample(self.ISSUES, k=random.randint(0, 2)),
            "photos_count": random.randint(0, 10),
            "water_clarity_after": random.choice(["clear", "clear", "clear", "slightly_cloudy", "needs_follow_up"]),
            "visit_cost": round(random.uniform(0, 1500), 2),
            "chemicals_cost": round(random.uniform(0, 450), 2),
            "labor_cost": round(duration / 60.0 * random.uniform(80, 200), 2),
            "covered_by_plan": random.choice([True, False, False]),
            "currency": "SAR",
            "payment_status": random.choice(["covered_by_plan", "paid", "paid", "invoiced", "pending"]),
            "next_visit_date": (day + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "completed", "needs_repair", "cancelled", "no_access"]),
            "notes": random.choice(["", "Gate code provided", "Dog on property", "Customer requested morning visit", "Water was very green", "Filter needs replacement soon"]),
        }

    @keyword("Generate Pool Repair Order")
    def generate_pool_repair_order(self, pool=None, equipment=None, issue=None, days_from_now=None, status=None):
        """Generates a pool repair order with diagnosis, parts, labor, VAT and completion.

        Arguments:
        - ``pool`` (default ``None``): Optional swimming pool dictionary used to link fields.
        - ``equipment`` (default ``None``): Optional pool equipment dictionary used to link repair fields.
        - ``issue`` (default ``None``): Optional issue description override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``repair_id``, ``repair_number``, ``pool_id``, ``pool_name``, ``customer_name``, ``customer_phone``, ``city``, ``address``, ``equipment_id``, ``equipment_type``, ``equipment_brand``, ``reported_issue``, ``diagnosis``, ``repair_type``, ``scheduled_date``, ``scheduled_time``, ``technician_name``, ``labor_hours``, ``labor_rate``, ``labor_cost``, ``parts``, ``parts_cost``, ``subtotal``, ``vat``, ``total``, ``currency``, ``deposit_paid``, ``warranty_days``, ``completed``, ``completed_date``, ``parts_ordered``, ``pool_back_in_service``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pool Repair Order |
        """
        pool = pool or self.generate_swimming_pool()
        equipment = equipment or self.generate_pool_equipment(pool)
        issue = issue or random.choice(self.ISSUES)
        if issue not in self.ISSUES:
            issue = random.choice(self.ISSUES)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7]))
        labor_hours = round(random.uniform(0.5, 8.0), 1)
        labor_rate = round(random.uniform(100, 280), 2)
        labor_cost = round(labor_hours * labor_rate, 2)
        parts = []
        parts_total = 0.0
        for part, cost in random.sample([("Pump seal kit", 180), ("Impeller", 350), ("Pressure gauge", 120), ("Filter cartridge", 450), ("Salt cell", 1800), ("Heater element", 950), ("Pool light", 600), ("Skimmer basket", 90), ("Timer", 250), ("Pipe fitting", 60)], k=random.randint(0, 3)):
            parts.append({"part": part, "cost": round(cost * random.uniform(0.9, 1.2), 2)})
            parts_total += parts[-1]["cost"]
        parts_total = round(parts_total, 2)
        subtotal = round(labor_cost + parts_total, 2)
        vat = round(subtotal * 0.15, 2)
        today = date.today()
        completed = day <= today and random.choice([True, False])
        return {
            "repair_id": f"prep_{secrets.token_hex(4)}",
            "repair_number": f"PR-{day.year}-{random.randint(10000, 99999)}",
            "pool_id": pool.get("pool_id"),
            "pool_name": pool.get("name"),
            "customer_name": pool.get("customer_name"),
            "customer_phone": pool.get("customer_phone"),
            "city": pool.get("city"),
            "address": pool.get("address"),
            "equipment_id": equipment.get("equipment_id"),
            "equipment_type": equipment.get("equipment_type"),
            "equipment_brand": equipment.get("brand"),
            "reported_issue": issue,
            "diagnosis": f"{issue} traced to {equipment.get('equipment_type', 'equipment')} - {random.choice(['worn seal', 'damaged part', 'blocked line', 'electrical fault', 'normal wear', 'needs replacement'])}",
            "repair_type": random.choice(["Diagnostic", "Part Replacement", "Repair", "Full Equipment Replacement", "Preventive Service"]),
            "scheduled_date": day.isoformat(),
            "scheduled_time": random.choice(["09:00", "10:00", "11:00", "13:00", "15:00"]),
            "technician_name": self._person(),
            "labor_hours": labor_hours,
            "labor_rate": labor_rate,
            "labor_cost": labor_cost,
            "parts": parts,
            "parts_cost": parts_total,
            "subtotal": subtotal,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "deposit_paid": 0.0,
            "warranty_days": random.choice([0, 30, 60, 90, 180]),
            "completed": completed,
            "completed_date": (day + timedelta(days=random.randint(0, 2))).isoformat() if completed else None,
            "parts_ordered": bool(parts),
            "pool_back_in_service": completed and random.choice([True, False]),
            "status": status or ("completed" if completed else random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "waiting_parts", "completed", "cancelled"])),
            "notes": random.choice(["", "Customer approved parts", "Order salt cell", "Temporary bypass installed", "Schedule after parts arrive"]),
        }

    @keyword("Generate Pool Service Plan")
    def generate_pool_service_plan(self, pool=None, customer_name=None, plan_type=None, start_days_ago=None, status=None):
        """Generates a recurring pool service plan with visits, pricing, start/end and status.

        Arguments:
        - ``pool`` (default ``None``): Optional swimming pool dictionary used to link fields.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan_type`` (default ``None``): Optional service plan type override.
        - ``start_days_ago`` (default ``None``): Optional number of days before today when the record started.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_number``, ``pool_id``, ``pool_name``, ``customer_name``, ``customer_phone``, ``city``, ``plan_type``, ``visits_per_month``, ``visits_completed``, ``price_per_month``, ``currency``, ``includes_chemicals``, ``includes_equipment_check``, ``includes_filter_service``, ``priority_service``, ``start_date``, ``end_date``, ``days_until_expiry``, ``auto_renew``, ``discount_percent``, ``payment_method``, ``payment_status``, ``preferred_visit_day``, ``preferred_time``, ``technician_name``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pool Service Plan |
        """
        pool = pool or self.generate_swimming_pool()
        customer_name = customer_name or pool.get("customer_name")
        plan_type = plan_type or random.choice(["Weekly Service", "Bi-Weekly Service", "Monthly Service", "Chemical Only", "Full Service", "Seasonal Opening/Closing", "Commercial Contract"])
        if plan_type not in ["Weekly Service", "Bi-Weekly Service", "Monthly Service", "Chemical Only", "Full Service", "Seasonal Opening/Closing", "Commercial Contract"]:
            plan_type = "Weekly Service"
        visits_per_month = {"Weekly Service": 4, "Bi-Weekly Service": 2, "Monthly Service": 1, "Chemical Only": 2, "Full Service": 4, "Seasonal Opening/Closing": 1, "Commercial Contract": 8}.get(plan_type, 2)
        price_map = {"Weekly Service": 700, "Bi-Weekly Service": 450, "Monthly Service": 300, "Chemical Only": 380, "Full Service": 1100, "Seasonal Opening/Closing": 900, "Commercial Contract": 3500}
        price = float(price_map.get(plan_type, 600))
        start = date.today() - timedelta(days=int(start_days_ago) if start_days_ago is not None else random.randint(0, 300))
        end = start + timedelta(days=365)
        return {
            "plan_id": f"ppln_{secrets.token_hex(4)}",
            "plan_number": f"PLAN-{random.randint(100000, 999999)}",
            "pool_id": pool.get("pool_id"),
            "pool_name": pool.get("name"),
            "customer_name": customer_name,
            "customer_phone": pool.get("customer_phone"),
            "city": pool.get("city"),
            "plan_type": plan_type,
            "visits_per_month": visits_per_month,
            "visits_completed": random.randint(0, visits_per_month * 8),
            "price_per_month": price,
            "currency": "SAR",
            "includes_chemicals": plan_type in ("Full Service", "Chemical Only", "Commercial Contract") or random.choice([False, True]),
            "includes_equipment_check": plan_type in ("Full Service", "Weekly Service", "Commercial Contract"),
            "includes_filter_service": plan_type in ("Full Service", "Commercial Contract") and random.choice([True, False]),
            "priority_service": plan_type in ("Full Service", "Commercial Contract"),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_until_expiry": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "discount_percent": random.choice([0, 0, 5, 10]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "pending", "overdue"]),
            "preferred_visit_day": random.choice(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Saturday"]),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening"]),
            "technician_name": pool.get("technician_name", self._person()),
            "status": status or ("active" if end >= date.today() else random.choice(["expired", "cancelled", "pending_renewal"])),
            "notes": random.choice(["", "Includes monthly filter clean", "Gate code on file", "Customer supplies chlorine", "Pool rented short-term in summer"]),
        }

    @keyword("Generate Pool Water Treatment")
    def generate_pool_water_treatment(self, pool=None, reading=None, treatment_type=None, status=None):
        """Generates a pool water treatment with chemicals, quantities, dosage, cost and result.

        Arguments:
        - ``pool`` (default ``None``): Optional swimming pool dictionary used to link fields.
        - ``reading`` (default ``None``): Optional chemical reading dictionary used to link treatment fields.
        - ``treatment_type`` (default ``None``): Optional treatment type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``treatment_id``, ``treatment_number``, ``pool_id``, ``pool_name``, ``customer_name``, ``city``, ``reading_id``, ``treatment_date``, ``treatment_time``, ``treatment_type``, ``prior_status``, ``treatments``, ``total_chemicals_kg_or_l``, ``dosing_method``, ``circulation_hours``, ``retest_after_hours``, ``chemical_cost``, ``vat``, ``total``, ``currency``, ``operator``, ``safety_precautions``, ``pool_reopened_after_hours``, ``result``, ``follow_up_required``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pool Water Treatment |
        """
        pool = pool or self.generate_swimming_pool()
        reading = reading or self.generate_pool_chemical_reading(pool=pool)
        treatment_type = treatment_type or random.choice(["Shock Treatment", "pH Adjustment", "Alkalinity Adjustment", "Algae Treatment", "Clarifier Treatment", "Flocculant Treatment", "Stabilizer Adjustment", "Partial Drain & Refill", "Salt Adjustment"])
        treatments = []
        total_cost = 0.0
        for chemical, qty, unit, cost in random.sample([("Granular chlorine shock", 1, "kg", 120), ("Liquid chlorine 10%", 5, "L", 90), ("Muriatic acid", 2, "L", 45), ("Sodium bicarbonate", 3, "kg", 75), ("Calcium chloride", 5, "kg", 110), ("Algaecide", 1, "L", 130), ("Clarifier", 0.5, "L", 100), ("Cyanuric acid", 1, "kg", 95), ("Salt", 40, "kg", 160), ("Flocculant", 1, "L", 85)], k=random.randint(1, 3)):
            amount = round(qty * random.uniform(0.8, 2.0), 2)
            cost_value = round(amount * cost / max(0.1, qty), 2)
            total_cost += cost_value
            treatments.append({"chemical": chemical, "quantity": amount, "unit": unit, "cost": cost_value})
        total_cost = round(total_cost, 2)
        vat = round(total_cost * 0.15, 2)
        day = date.today()
        return {
            "treatment_id": f"ptrt_{secrets.token_hex(4)}",
            "treatment_number": f"PWT-{day.year}-{random.randint(10000, 99999)}",
            "pool_id": pool.get("pool_id"),
            "pool_name": pool.get("name"),
            "customer_name": pool.get("customer_name"),
            "city": pool.get("city"),
            "reading_id": reading.get("reading_id"),
            "treatment_date": day.isoformat(),
            "treatment_time": random.choice(["07:00", "08:00", "09:00", "17:00", "18:00", "20:00"]),
            "treatment_type": treatment_type,
            "prior_status": reading.get("status", random.choice(self.CHEMICAL_TEST_STATUSES)),
            "treatments": treatments,
            "total_chemicals_kg_or_l": round(sum(t["quantity"] for t in treatments), 2),
            "dosing_method": random.choice(["Broadcast across surface", "Diluted near return jets", "Skimmer dosing", "Pre-dissolved and poured", "Spot treatment"]),
            "circulation_hours": random.choice([4, 6, 8, 12, 24]),
            "retest_after_hours": random.choice([2, 4, 6, 12, 24]),
            "chemical_cost": total_cost,
            "vat": vat,
            "total": round(total_cost + vat, 2),
            "currency": "SAR",
            "operator": self._person(),
            "safety_precautions": random.sample(["Add chemicals to water, not water to chemicals", "Never mix chlorine with acid", "Wear gloves and goggles", "Keep children out of pool", "Store chemicals in cool dry place", "Ventilate area"], k=random.randint(2, 4)),
            "pool_reopened_after_hours": random.choice([1, 2, 4, 6, 24]),
            "result": random.choice(["improved", "improved", "clear_after_retest", "needs_follow_up", "no_change"]),
            "follow_up_required": random.choice([True, True, False]),
            "status": status or random.choice(["planned", "planned", "applied", "applied", "applied", "completed", "completed", "retest_required"]),
            "notes": random.choice(["", "Pool was green before shock", "Customer advised to brush walls", "Backwash filter tomorrow", "Retest pH in 4 hours"]),
        }
