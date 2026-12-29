import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SolarPowerDataGenerator:
    """
    Robot Framework library for solar/PV project test data: solar panels,
    inverters, installations, production readings, permits, maintenance and
    savings reports.

    Examples:
    | ${panel}= | Generate Solar Panel | technology="Monocrystalline" |
    | ${system}= | Generate Solar Installation | capacity_kw=50 |
    | ${reading}= | Generate Solar Production Reading | system=${system} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TECHNOLOGIES = ["Monocrystalline", "Polycrystalline", "Thin Film", "Bifacial", "TOPCon", "HJT", "Perovskite", "Concentrated PV"]
    SYSTEM_TYPES = ["Residential Rooftop", "Commercial Rooftop", "Industrial Rooftop", "Utility-Scale Ground Mount", "Carport", "Floating Solar", "Agrivoltaic", "Off-Grid Hybrid", "Solar Water Pumping", "Community Solar"]
    MOUNTING = ["Roof Mount - Pitched", "Roof Mount - Flat Ballast", "Ground Mount Fixed", "Single-Axis Tracker", "Dual-Axis Tracker", "Carport Canopy", "Floating Pontoon", "Wall Mount"]
    INVERTER_TYPES = ["String Inverter", "Central Inverter", "Microinverter", "Hybrid Inverter", "Battery Inverter", "Optimizer + String"]
    BATTERY_TYPES = ["Lithium Iron Phosphate (LFP)", "NMC Lithium", "Lead Acid", "Flow Battery", "Saltwater", "None"]
    PANEL_BRANDS = ["Jinko Solar", "LONGi", "Trina Solar", "Canadian Solar", "JA Solar", "First Solar", "REC", "SunPower", "Talesun", "Local Assembly"]
    INVERTER_BRANDS = ["Huawei", "SMA", "SolarEdge", "Fronius", "Sungrow", "ABB", "GoodWe", "Growatt", "Delta", "Tesla", "Schneider"]
    STATUSES = ["planned", "permitting", "approved", "installation", "commissioning", "operational", "operational", "operational", "degraded", "fault", "offline", "decommissioned"]
    ALERTS = ["Low production", "Inverter fault", "Grid outage", "High temperature", "Dust accumulation", "String fault", "Battery low", "Export limit reached", "Communication lost", "Blown fuse"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk", "Abha"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SolarPowerDataGenerator.FIRST_NAMES)} {random.choice(SolarPowerDataGenerator.LAST_NAMES)}"

    @keyword("Get Solar Technologies")
    def get_solar_technologies(self):
        """Returns supported solar PV cell technologies.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Solar Technologies |
        """
        return list(self.TECHNOLOGIES)

    @keyword("Get Solar System Types")
    def get_solar_system_types(self):
        """Returns supported solar installation types.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Solar System Types |
        """
        return list(self.SYSTEM_TYPES)

    @keyword("Generate Solar Panel")
    def generate_solar_panel(self, model=None, technology=None, brand=None, wattage=None, price=None):
        """Generates a solar panel product with wattage, efficiency, dimensions, warranty and price.

        Arguments:
        - ``model`` (default ``None``): Optional model override.
        - ``technology`` (default ``None``): Optional solar panel technology override.
        - ``brand`` (default ``None``): Optional brand override.
        - ``wattage`` (default ``None``): Optional panel wattage in watts.
        - ``price`` (default ``None``): Optional price override (SAR).

        Returns:
        Dictionary with keys: ``panel_id``, ``sku``, ``brand``, ``model``, ``technology``, ``wattage_w``, ``efficiency_percent``, ``length_mm``, ``width_mm``, ``thickness_mm``, ``weight_kg``, ``cell_count``, ``bifacial``, ``bifaciality_factor``, ``temperature_coefficient_percent_c``, ``max_voltage_v``, ``max_current_a``, ``frame_material``, ``glass_type``, ``junction_box_ip_rating``, ``connector_type``, ``degradation_rate_percent_year``, ``performance_warranty_years``, ``product_warranty_years``, ``hail_resistance``, ``salt_mist_certified``, ``ammonia_resistant``, ``pid_resistant``, ``fire_rating``, ``price``, ``cost``, ``currency``, ``stock_quantity``, ``status``, ``datasheet_url``.

        Example:
        | ${result}= | Generate Solar Panel |
        """
        technology = technology or random.choice(self.TECHNOLOGIES)
        if technology not in self.TECHNOLOGIES:
            raise ValueError(f"Unsupported technology '{technology}'")
        brand = brand or random.choice(self.PANEL_BRANDS)
        wattage = int(wattage) if wattage is not None else random.choice([350, 400, 420, 450, 500, 550, 600, 660, 700, 800])
        efficiency = round(random.uniform(18.5, 23.5) * (1.04 if technology in ("TOPCon", "HJT") else 1.0), 2)
        panel_price = round(float(price), 2) if price is not None else round(wattage * random.uniform(1.1, 2.2), 2)
        return {
            "panel_id": f"pnl_{secrets.token_hex(4)}",
            "sku": f"PV-{brand[:3].upper()}-{technology[:3].upper()}-{wattage}",
            "brand": brand,
            "model": model or f"{brand.split()[0]} {wattage}W {technology[:6]}",
            "technology": technology,
            "wattage_w": wattage,
            "efficiency_percent": efficiency,
            "length_mm": random.choice([1722, 1762, 1822, 1960, 2172, 2382]),
            "width_mm": random.choice([1038, 1048, 1134, 1303]),
            "thickness_mm": random.choice([30, 32, 35, 40]),
            "weight_kg": round(random.uniform(12, 38), 1),
            "cell_count": random.choice([60, 72, 108, 120, 132, 144, 156]),
            "bifacial": technology == "Bifacial" or random.choice([False, False, True]),
            "bifaciality_factor": round(random.uniform(0.65, 0.85), 2) if technology == "Bifacial" else None,
            "temperature_coefficient_percent_c": round(random.uniform(-0.45, -0.25), 3),
            "max_voltage_v": random.choice([1000, 1500]),
            "max_current_a": round(random.uniform(9, 20), 2),
            "frame_material": random.choice(["Anodized Aluminum", "Black Aluminum", "Composite"]),
            "glass_type": random.choice(["Tempered Glass", "Anti-reflective Glass", "Dual Glass", "Bifacial Glass"]),
            "junction_box_ip_rating": random.choice(["IP65", "IP67", "IP68"]),
            "connector_type": random.choice(["MC4", "MC4 Compatible", "H4", "T4"]),
            "degradation_rate_percent_year": round(random.uniform(0.3, 0.6), 2),
            "performance_warranty_years": random.choice([25, 25, 30, 35, 40]),
            "product_warranty_years": random.choice([10, 12, 15, 20, 25]),
            "hail_resistance": random.choice(["25mm @ 23m/s", "35mm @ 27m/s", "40mm @ 30m/s", "Tested"]),
            "salt_mist_certified": random.choice([True, False]),
            "ammonia_resistant": random.choice([True, False]),
            "pid_resistant": random.choice([True, True, False]),
            "fire_rating": random.choice(["Class A", "Class B", "Class C", "IEC Class C"]),
            "price": panel_price,
            "cost": round(panel_price * random.uniform(0.65, 0.82), 2),
            "currency": "SAR",
            "stock_quantity": random.randint(0, 5000),
            "status": random.choice(["active", "active", "active", "new", "discontinued", "out_of_stock"]),
            "datasheet_url": f"https://cdn.solar.example.com/datasheet/{secrets.token_hex(4)}.pdf",
        }

    @keyword("Generate Solar Inverter")
    def generate_solar_inverter(self, brand=None, inverter_type=None, capacity_kw=None, phase=None):
        """Generates a solar inverter with capacity, MPPT, efficiency, protections and price.

        Arguments:
        - ``brand`` (default ``None``): Optional brand override.
        - ``inverter_type`` (default ``None``): Optional inverter type override.
        - ``capacity_kw`` (default ``None``): Optional system capacity in kilowatts.
        - ``phase`` (default ``None``): Optional phase value used to override the generated default; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``inverter_id``, ``sku``, ``brand``, ``model``, ``inverter_type``, ``capacity_kw``, ``max_dc_input_kw``, ``mppt_count``, ``strings_per_mppt``, ``max_input_voltage_v``, ``efficiency_percent``, ``european_efficiency_percent``, ``phase``, ``nominal_grid_voltage_v``, ``frequency_hz``, ``protection_rating``, ``cooling``, ``battery_ready``, ``built_in_meter``, ``monitoring``, ``warranty_years``, ``price``, ``cost``, ``currency``, ``stock_quantity``, ``status``.

        Example:
        | ${result}= | Generate Solar Inverter |
        """
        brand = brand or random.choice(self.INVERTER_BRANDS)
        inverter_type = inverter_type or random.choice(self.INVERTER_TYPES)
        if inverter_type not in self.INVERTER_TYPES:
            inverter_type = "String Inverter"
        capacity = round(float(capacity_kw), 2) if capacity_kw is not None else random.choice([3, 5, 8, 10, 15, 20, 30, 50, 100, 250, 1000])
        phase = phase or ("Single Phase" if capacity <= 10 else "Three Phase")
        price = round(capacity * random.uniform(300, 900), 2)
        return {
            "inverter_id": f"inv_{secrets.token_hex(4)}",
            "sku": f"INV-{brand[:3].upper()}-{int(capacity)}K",
            "brand": brand,
            "model": f"{brand} {inverter_type.split()[0]} {int(capacity)}kW {phase.split()[0]}",
            "inverter_type": inverter_type,
            "capacity_kw": capacity,
            "max_dc_input_kw": round(capacity * random.uniform(1.1, 1.5), 2),
            "mppt_count": random.randint(1, 12),
            "strings_per_mppt": random.randint(1, 6),
            "max_input_voltage_v": random.choice([600, 1000, 1100, 1500]),
            "efficiency_percent": round(random.uniform(95.5, 98.8), 2),
            "european_efficiency_percent": round(random.uniform(95.0, 98.5), 2),
            "phase": phase,
            "nominal_grid_voltage_v": random.choice([230, 400, 480, 690]),
            "frequency_hz": random.choice([50, 60]),
            "protection_rating": random.choice(["IP65", "IP66", "IP67", "IP68"]),
            "cooling": random.choice(["Natural convection", "Smart forced air", "Liquid cooled", "Fan cooled"]),
            "battery_ready": inverter_type in ("Hybrid Inverter", "Battery Inverter") or random.choice([True, False]),
            "built_in_meter": random.choice([True, True, False]),
            "monitoring": random.choice(["WiFi", "Ethernet", "4G", "WiFi + LAN", "RS485", "Modbus"]),
            "warranty_years": random.choice([5, 10, 10, 12, 15, 20]),
            "price": price,
            "cost": round(price * random.uniform(0.65, 0.82), 2),
            "currency": "SAR",
            "stock_quantity": random.randint(0, 500),
            "status": random.choice(["active", "active", "active", "out_of_stock", "discontinued"]),
        }

    @keyword("Generate Solar Installation")
    def generate_solar_installation(self, project_name=None, system_type=None, customer_name=None, capacity_kw=None, city=None, status=None):
        """Generates a solar installation with capacity, panels, inverters, mounting, cost and status.

        Arguments:
        - ``project_name`` (default ``None``): Optional project name override.
        - ``system_type`` (default ``None``): Optional solar system type override.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``capacity_kw`` (default ``None``): Optional system capacity in kilowatts.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``system_id``, ``system_code``, ``project_name``, ``system_type``, ``customer_name``, ``customer_type``, ``city``, ``address``, ``latitude``, ``longitude``, ``capacity_kwp``, ``panel_count``, ``panel_wattage``, ``panel_technology``, ``inverter_count``, ``inverter_capacity_kw``, ``inverter_type``, ``mounting_type``, ``tilt_angle_deg``, ``azimuth_deg``, ``array_orientation``, ``shading_loss_percent``, ``soiling_loss_percent``, ``temperature_loss_percent``, ``inverter_loss_percent``, ``dc_ac_ratio``, ``annual_production_kwh``, ``annual_yield_kwh_per_kwp``, ``performance_ratio``, ``co2_avoided_tons_year``, ``battery_capacity_kwh``, ``battery_type``, ``grid_connection_type``, ``export_limit_kw``, ``total_cost``, ``cost_per_kwp``, ``subsidy_amount``, ``payback_years``, ``currency``, ``epc_contractor``, ``designer``, ``start_date``, ``commissioning_date``, ``duration_days``, ``warranty_years``, ``permit_number``, ``permit_status``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Installation |
        """
        system_type = system_type or random.choice(self.SYSTEM_TYPES)
        if system_type not in self.SYSTEM_TYPES:
            system_type = random.choice(self.SYSTEM_TYPES)
        city = city or random.choice(self.CITIES)
        is_utility = "Utility" in system_type or "Community" in system_type
        capacity = round(float(capacity_kw), 2) if capacity_kw is not None else (round(random.uniform(1000, 200000), 1) if is_utility else round(random.uniform(5, 500), 1))
        panel_w = random.choice([450, 500, 550, 600, 700])
        panel_count = max(1, int(capacity * 1000 / panel_w * random.uniform(1.05, 1.25)))
        inverter_count = max(1, int(capacity / random.uniform(20, 100)))
        specific_yield = random.uniform(1450, 2050)
        annual_kwh = round(capacity * specific_yield, 1)
        cost_per_kw = round(random.uniform(2800, 4500) if not is_utility else random.uniform(1600, 2600), 2)
        total_cost = round(capacity * cost_per_kw, 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        duration = random.randint(14, 300)
        return {
            "system_id": f"sst_{secrets.token_hex(5)}",
            "system_code": f"PV-{start.year}-{random.randint(1000, 9999)}",
            "project_name": project_name or f"{city} {system_type} {random.choice(['Phase 1', 'Phase 2', 'Plant A', 'Plant B', 'Rooftop', 'Farm', 'Mall Project'])}",
            "system_type": system_type,
            "customer_name": customer_name or (random.choice(["Saudi Electricity Co.", "Al Noor Group", "Riyadh Holding", "Private Villa Owner", "Industrial City", "NEOM Energy"]) if is_utility else self._person()),
            "customer_type": "Utility" if is_utility else random.choice(["Residential", "Commercial", "Industrial", "Government", "Agricultural", "Educational"]),
            "city": city,
            "address": f"{random.choice(['King Fahd Road', 'Industrial Area', 'Highway Road', 'Desert Plot', 'Riyadh Industrial City'])}, {city}",
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "capacity_kwp": capacity,
            "panel_count": panel_count,
            "panel_wattage": panel_w,
            "panel_technology": random.choice(self.TECHNOLOGIES),
            "inverter_count": inverter_count,
            "inverter_capacity_kw": round(capacity / max(1, inverter_count), 2),
            "inverter_type": random.choice(self.INVERTER_TYPES),
            "mounting_type": random.choice(self.MOUNTING),
            "tilt_angle_deg": random.choice([0, 10, 15, 20, 25, 30]),
            "azimuth_deg": random.choice([0, 90, 180, 270]),
            "array_orientation": random.choice(["South", "South-East", "South-West", "East-West", "North"]),
            "shading_loss_percent": round(random.uniform(0, 12), 1),
            "soiling_loss_percent": round(random.uniform(1, 8), 1),
            "temperature_loss_percent": round(random.uniform(4, 15), 1),
            "inverter_loss_percent": round(random.uniform(2, 5), 1),
            "dc_ac_ratio": round(random.uniform(1.1, 1.4), 2),
            "annual_production_kwh": annual_kwh,
            "annual_yield_kwh_per_kwp": round(specific_yield, 1),
            "performance_ratio": round(random.uniform(0.72, 0.88), 2),
            "co2_avoided_tons_year": round(annual_kwh * 0.0006, 2),
            "battery_capacity_kwh": round(random.uniform(5, 2000), 1) if random.choice([False, False, True]) else 0.0,
            "battery_type": random.choice(self.BATTERY_TYPES) if random.random() < 0.3 else None,
            "grid_connection_type": random.choice(["Net Metering", "Net Billing", "Self-Consumption", "Feed-in Tariff", "Off-Grid", "PPA", "Wheeling"]),
            "export_limit_kw": round(capacity * random.uniform(0.2, 1.0), 2),
            "total_cost": total_cost,
            "cost_per_kwp": cost_per_kw,
            "subsidy_amount": round(total_cost * random.uniform(0, 0.25), 2) if random.random() < 0.4 else 0.0,
            "payback_years": round(total_cost / max(1.0, annual_kwh * random.uniform(0.18, 0.35)), 1),
            "currency": "SAR",
            "epc_contractor": random.choice(["Saudi Solar EPC", "Gulf Energy Solutions", "Riyadh Sun Power", "Al Noor Renewables", "International EPC", "In-house"]),
            "designer": self._person(),
            "start_date": start.isoformat(),
            "commissioning_date": (start + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "warranty_years": random.choice([5, 10, 15, 20, 25]),
            "permit_number": f"PVP-{random.randint(100000, 999999)}",
            "permit_status": random.choice(["approved", "approved", "pending", "not_required"]),
            "status": status or random.choice(self.STATUSES),
            "notes": random.choice(["", "Net metering application submitted", "Grid connection delayed", "Bifacial panels on tracker", "Battery addition phase 2"]),
        }

    @keyword("Generate Solar Production Reading")
    def generate_solar_production_reading(self, system=None, reading_date=None, status=None):
        """Generates a solar production reading with generation, irradiance, PR, temperature and alerts.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``reading_date`` (default ``None``): Optional reading date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``reading_id``, ``system_id``, ``system_code``, ``system_name``, ``city``, ``capacity_kwp``, ``reading_date``, ``reading_time``, ``interval``, ``energy_kwh``, ``peak_power_kw``, ``capacity_factor_percent``, ``specific_yield_kwh_kwp``, ``irradiance_kwh_m2``, ``peak_sun_hours``, ``ambient_temperature_c``, ``module_temperature_c``, ``performance_ratio``, ``inverter_efficiency_percent``, ``self_consumption_kwh``, ``export_kwh``, ``import_kwh``, ``battery_charged_kwh``, ``battery_discharged_kwh``, ``battery_soc_percent``, ``grid_frequency_hz``, ``grid_voltage_v``, ``co2_avoided_kg``, ``savings_amount``, ``currency``, ``alerts``, ``alert_count``, ``communication_status``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Production Reading |
        """
        system = system or self.generate_solar_installation()
        day = date.fromisoformat(str(reading_date)[:10]) if reading_date else date.today() - timedelta(days=random.randint(0, 30))
        capacity = float(system.get("capacity_kwp", 50))
        season_factor = random.uniform(0.55, 1.0)
        daily_kwh = round(capacity * random.uniform(3.5, 6.5) * season_factor, 2)
        peak_kw = round(capacity * random.uniform(0.55, 0.95) * season_factor, 2)
        system_kwh = round(float(system.get("battery_capacity_kwh", 0)) * random.uniform(0.2, 0.9), 2) if float(system.get("battery_capacity_kwh", 0)) > 0 else 0.0
        alerts = []
        if random.random() < 0.2:
            alerts.append(random.choice(self.ALERTS))
        return {
            "reading_id": f"spr_{secrets.token_hex(4)}",
            "system_id": system.get("system_id"),
            "system_code": system.get("system_code"),
            "system_name": system.get("project_name"),
            "city": system.get("city"),
            "capacity_kwp": capacity,
            "reading_date": day.isoformat(),
            "reading_time": random.choice(["06:00", "12:00", "17:30", "23:59"]),
            "interval": random.choice(["Daily", "Hourly", "15-Minute", "Monthly"]),
            "energy_kwh": daily_kwh,
            "peak_power_kw": peak_kw,
            "capacity_factor_percent": round(daily_kwh / max(0.1, capacity * 24) * 100.0, 2),
            "specific_yield_kwh_kwp": round(daily_kwh / max(0.1, capacity), 2),
            "irradiance_kwh_m2": round(random.uniform(4.5, 8.0), 2),
            "peak_sun_hours": round(random.uniform(4.5, 8.0), 2),
            "ambient_temperature_c": round(random.uniform(22, 46), 1),
            "module_temperature_c": round(random.uniform(30, 68), 1),
            "performance_ratio": round(random.uniform(0.7, 0.9), 2),
            "inverter_efficiency_percent": round(random.uniform(95.5, 98.5), 2),
            "self_consumption_kwh": round(daily_kwh * random.uniform(0.2, 0.9), 2),
            "export_kwh": round(daily_kwh * random.uniform(0.1, 0.8), 2),
            "import_kwh": round(random.uniform(0, 50), 2),
            "battery_charged_kwh": round(system_kwh * random.uniform(0.5, 1.0), 2) if system_kwh else 0.0,
            "battery_discharged_kwh": round(system_kwh * random.uniform(0.3, 0.9), 2) if system_kwh else 0.0,
            "battery_soc_percent": round(random.uniform(20, 100), 1) if system_kwh else None,
            "grid_frequency_hz": round(random.uniform(49.9, 50.1), 2),
            "grid_voltage_v": round(random.uniform(220, 410), 1),
            "co2_avoided_kg": round(daily_kwh * 0.6, 2),
            "savings_amount": round(daily_kwh * random.uniform(0.18, 0.35), 2),
            "currency": "SAR",
            "alerts": alerts,
            "alert_count": len(alerts),
            "communication_status": random.choice(["online", "online", "online", "offline", "intermittent"]),
            "status": status or ("warning" if alerts else random.choice(["normal", "normal", "normal", "normal", "normal", "degraded", "offline"])),
            "notes": random.choice(["", "Dusty panels - cleaning scheduled", "Inverter clipped at noon", "Grid outage 30 min", "High production day"]),
        }

    @keyword("Generate Solar Maintenance")
    def generate_solar_maintenance(self, system=None, maintenance_type=None, days_from_now=None, status=None):
        """Generates a solar maintenance visit with tasks, findings, production loss and cost.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``work_order_number``, ``system_id``, ``system_code``, ``system_name``, ``city``, ``maintenance_type``, ``maintenance_date``, ``start_time``, ``duration_hours``, ``crew_size``, ``technician_name``, ``tasks``, ``panels_cleaned``, ``inverters_serviced``, ``findings``, ``faults_fixed``, ``panels_replaced``, ``production_loss_kwh``, ``production_loss_value``, ``scheduled_downtime_hours``, ``spare_parts_used``, ``labor_cost``, ``parts_cost``, ``total_cost``, ``currency``, ``completion_report``, ``next_maintenance_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Maintenance |
        """
        system = system or self.generate_solar_installation()
        maintenance_type = maintenance_type or random.choice(["Panel Cleaning", "Inverter Inspection", "Thermal Imaging", "String Testing", "Connector Check", "Vegetation Control", "Tracker Inspection", "Battery Check", "Electrical Audit", "Annual Preventive Maintenance", "Corrective Repair"])
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, -3, 0, 1, 2, 5, 7, 14, 30]))
        duration = random.choice([1, 2, 3, 4, 6, 8, 12])
        loss = round(float(system.get("annual_production_kwh", 100000)) / 365.0 * duration / 24.0, 2)
        labor_cost = round(duration * random.uniform(80, 300), 2)
        parts_cost = round(random.uniform(0, 3500), 2)
        total_cost = round(labor_cost + parts_cost, 2)
        return {
            "maintenance_id": f"smt_{secrets.token_hex(4)}",
            "work_order_number": f"SM-{day.year}-{random.randint(10000, 99999)}",
            "system_id": system.get("system_id"),
            "system_code": system.get("system_code"),
            "system_name": system.get("project_name"),
            "city": system.get("city"),
            "maintenance_type": maintenance_type,
            "maintenance_date": day.isoformat(),
            "start_time": random.choice(["06:00", "07:00", "08:00", "16:00", "17:00"]),
            "duration_hours": duration,
            "crew_size": random.randint(1, 8),
            "technician_name": self._person(),
            "tasks": random.sample(["Clean panels", "Inspect inverter", "Check DC cables", "Test strings", "Thermal scan", "Tighten connectors", "Clear vegetation", "Check earthing", "Verify monitoring", "Battery diagnostics"], k=random.randint(2, 5)),
            "panels_cleaned": int(system.get("panel_count", 100)) if "Cleaning" in maintenance_type else 0,
            "inverters_serviced": int(system.get("inverter_count", 2)),
            "findings": random.sample(["None", "None", "Dust accumulation", "Hotspot detected", "Loose connector", "Low string current", "Inverter fan noisy", "Broken panel glass", "Vegetation shading", "Battery capacity reduced"], k=random.randint(1, 2)),
            "faults_fixed": random.randint(0, 3),
            "panels_replaced": random.randint(0, 3),
            "production_loss_kwh": loss,
            "production_loss_value": round(loss * random.uniform(0.18, 0.35), 2),
            "scheduled_downtime_hours": random.choice([0, 0, 1, 2, 4]),
            "spare_parts_used": random.sample(["None", "MC4 connectors", "Fuse", "String cable", "Inverter fan", "Panel", "Thermal paste"], k=random.randint(1, 2)),
            "labor_cost": labor_cost,
            "parts_cost": parts_cost,
            "total_cost": total_cost,
            "currency": "SAR",
            "completion_report": random.choice(["completed", "completed", "pending", "follow_up"]),
            "next_maintenance_date": (day + timedelta(days=random.choice([30, 60, 90, 180, 365]))).isoformat(),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "completed", "needs_follow_up", "cancelled"]),
            "notes": random.choice(["", "Cleaning improved output", "Hotspot module replaced", "Monitor string 4", "Battery firmware updated"]),
        }

    @keyword("Generate Solar Permit")
    def generate_solar_permit(self, system=None, authority=None, days_from_now=None, status=None):
        """Generates a solar permit/application with authority, capacity, inspection and approval.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``authority`` (default ``None``): Optional permit authority override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``system_id``, ``system_code``, ``project_name``, ``city``, ``authority``, ``permit_type``, ``capacity_kwp``, ``application_date``, ``submitted_date``, ``target_date``, ``fee``, ``currency``, ``status``, ``approved``, ``approval_date``, ``valid_until``, ``inspection_required``, ``inspection_date``, ``documents``, ``missing_documents``, ``reviewer``, ``rejection_reason``, ``notes``.

        Example:
        | ${result}= | Generate Solar Permit |
        """
        system = system or self.generate_solar_installation()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-30, -7, 0, 3, 7, 14, 30]))
        authority = authority or random.choice(["Saudi Electricity Company", "Municipality", "Civil Defense", "Ministry of Energy", "Grid Operator", "Building Authority", "ZATCA"])
        approved = random.choice([True, True, False])
        return {
            "permit_id": f"sprm_{secrets.token_hex(4)}",
            "permit_number": f"SP-{day.year}-{random.randint(10000, 99999)}",
            "system_id": system.get("system_id"),
            "system_code": system.get("system_code"),
            "project_name": system.get("project_name"),
            "city": system.get("city"),
            "authority": authority,
            "permit_type": random.choice(["Net Metering Application", "Building Permit", "Electrical Permit", "Civil Defense Approval", "Grid Connection Agreement", "Land Use Permit", "Environmental Approval"]),
            "capacity_kwp": float(system.get("capacity_kwp", 50)),
            "application_date": (day - timedelta(days=random.randint(5, 30))).isoformat(),
            "submitted_date": (day - timedelta(days=random.randint(1, 20))).isoformat(),
            "target_date": day.isoformat(),
            "fee": round(random.uniform(0, 50000), 2),
            "currency": "SAR",
            "status": status or ("approved" if approved else random.choice(["prepared", "submitted", "under_review", "pending_documents", "inspection_scheduled", "approved", "rejected", "expired"])),
            "approved": approved,
            "approval_date": (day - timedelta(days=random.randint(0, 5))).isoformat() if approved else None,
            "valid_until": (day + timedelta(days=random.choice([180, 365, 730]))).isoformat() if approved else None,
            "inspection_required": random.choice([True, True, False]),
            "inspection_date": (day + timedelta(days=random.choice([1, 3, 5, 7]))).isoformat() if random.random() < 0.3 else None,
            "documents": random.sample(["Site plan", "Single line diagram", "Load calculation", "Panel datasheet", "Inverter datasheet", "Structural report", "Owner ID", "Title deed", "Insurance certificate"], k=random.randint(3, 7)),
            "missing_documents": random.sample(["Structural report", "Site plan", "Load calculation", "Single line diagram", "Owner ID"], k=random.randint(0, 2)) if not approved else [],
            "reviewer": self._person(),
            "rejection_reason": random.choice(["Incomplete documents", "Capacity exceeds approved limit", "Site plan mismatch", "Structural report missing", "Grid capacity unavailable"]) if not approved and random.random() < 0.7 else None,
            "notes": random.choice(["", "Expedite review requested", "Grid connection study required", "Additional earthing docs submitted"]),
        }

    @keyword("Generate Solar Savings Report")
    def generate_solar_savings_report(self, system=None, period_days=None, report_date=None):
        """Generates a solar savings/performance report with production, savings, payback and CO2.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``period_days`` (default ``None``): Optional number of days covered by the report.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``system_id``, ``system_code``, ``project_name``, ``city``, ``period_start``, ``period_end``, ``period_days``, ``capacity_kwp``, ``production_kwh``, ``expected_production_kwh``, ``performance_ratio``, ``self_consumed_kwh``, ``exported_kwh``, ``imported_kwh``, ``grid_availability_percent``, ``availability_percent``, ``specific_yield_kwh_kwp``, ``tariff_per_kwh``, ``export_tariff_per_kwh``, ``savings_amount``, ``export_credit``, ``total_benefit``, ``currency``, ``co2_avoided_tons``, ``equivalent_trees_planted``, ``equivalent_car_km_avoided``, ``diesel_litres_avoided``, ``system_cost``, ``cumulative_savings_to_date``, ``payback_remaining_years``, ``degradation_percent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Solar Savings Report |
        """
        system = system or self.generate_solar_installation()
        days = int(period_days) if period_days is not None else random.choice([30, 90, 180, 365])
        end = date.fromisoformat(str(report_date)[:10]) if report_date else date.today()
        start = end - timedelta(days=max(1, days))
        capacity = float(system.get("capacity_kwp", 50))
        production = round(capacity * random.uniform(4.0, 6.0) * days * random.uniform(0.85, 1.0), 1)
        self_consumed = round(production * random.uniform(0.35, 0.85), 1)
        exported = round(production - self_consumed, 1)
        tariff = round(random.uniform(0.18, 0.35), 2)
        export_tariff = round(tariff * random.uniform(0.4, 0.8), 2)
        savings = round(self_consumed * tariff + exported * export_tariff, 2)
        export_credit = round(exported * export_tariff, 2)
        co2 = round(production * 0.6, 1)
        return {
            "report_id": f"ssr_{secrets.token_hex(4)}",
            "report_number": f"SSR-{end.year}-{random.randint(1000, 9999)}",
            "system_id": system.get("system_id"),
            "system_code": system.get("system_code"),
            "project_name": system.get("project_name"),
            "city": system.get("city"),
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "period_days": days,
            "capacity_kwp": capacity,
            "production_kwh": production,
            "expected_production_kwh": round(production * random.uniform(0.9, 1.1), 1),
            "performance_ratio": round(random.uniform(0.72, 0.9), 2),
            "self_consumed_kwh": self_consumed,
            "exported_kwh": exported,
            "imported_kwh": round(random.uniform(0, 500), 1),
            "grid_availability_percent": round(random.uniform(95, 100), 1),
            "availability_percent": round(random.uniform(95, 100), 1),
            "specific_yield_kwh_kwp": round(production / max(0.1, capacity), 1),
            "tariff_per_kwh": tariff,
            "export_tariff_per_kwh": export_tariff,
            "savings_amount": savings,
            "export_credit": export_credit,
            "total_benefit": round(savings, 2),
            "currency": "SAR",
            "co2_avoided_tons": co2,
            "equivalent_trees_planted": int(co2 * 16),
            "equivalent_car_km_avoided": int(co2 * 6000),
            "diesel_litres_avoided": round(production * 0.25, 1),
            "system_cost": float(system.get("total_cost", 0)),
            "cumulative_savings_to_date": round(savings * random.uniform(1, 5), 2),
            "payback_remaining_years": round(random.uniform(0, 12), 1),
            "degradation_percent": round(random.uniform(0.3, 2.5), 2),
            "status": random.choice(["preliminary", "final", "final", "verified", "audited"]),
            "notes": random.choice(["", "Performance above expectation", "Cleaning recommended", "Inverter derating observed", "Glow credit applied"]),
        }
