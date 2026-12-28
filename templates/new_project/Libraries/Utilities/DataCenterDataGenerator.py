import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DataCenterDataGenerator:
    """
    Robot Framework library for data-center/colocation test data: facilities,
    server racks, servers, power/cooling readings, capacity plans, maintenance
    windows, access requests and incident tickets.

    Examples:
    | ${dc}= | Generate Data Center | tier="Tier III" |
    | ${rack}= | Generate Server Rack | data_center=${dc} |
    | ${server}= | Generate Server | rack=${rack} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TIERS = ["Tier I", "Tier II", "Tier III", "Tier III+", "Tier IV", "Edge", "Colocation"]
    COOLING_TYPES = ["Air Cooling", "Raised Floor", "In-Row Cooling", "Rear Door Heat Exchanger", "Direct Liquid Cooling", "Immersion Cooling", "Free Cooling", "Adiabatic"]
    UPS_CONFIGS = ["N", "N+1", "2N", "2N+1", "Distributed"]
    SERVER_TYPES = ["Rack Server", "Blade Server", "Tower Server", "Storage Array", "GPU Server", "Network Switch", "Firewall", "Load Balancer", "Backup Appliance", "Mainframe"]
    RACK_TYPES = ["42U Standard", "45U High Density", "48U High Density", "20U Network", "24U Edge", "42U Liquid Cooled"]
    ALERT_TYPES = ["High Temperature", "High Humidity", "Power Spike", "UPS on Battery", "Generator Start", "Cooling Failure", "Leak Detected", "Smoke Detected", "Door Alarm", "Network Degraded"]
    INCIDENT_TYPES = ["Power Outage", "Cooling Failure", "Network Outage", "Fire Suppression", "Water Leak", "Security Breach", "Hardware Failure", "UPS Failure", "Generator Failure", "Planned Maintenance"]
    CERTIFICATIONS = ["Uptime Institute", "ISO 27001", "ISO 22301", "PCI DSS", "SOC 2", "TIA-942", "LEED", "SASO"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "NEOM"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(DataCenterDataGenerator.FIRST_NAMES)} {random.choice(DataCenterDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _dc_code():
        return f"DC-{secrets.token_hex(3).upper()}"

    @keyword("Get Data Center Tiers")
    def get_data_center_tiers(self):
        """Returns supported data center tiers.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Data Center Tiers |
        """
        return list(self.TIERS)

    @keyword("Get Data Center Cooling Types")
    def get_data_center_cooling_types(self):
        """Returns supported cooling system types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Data Center Cooling Types |
        """
        return list(self.COOLING_TYPES)

    @keyword("Generate Data Center")
    def generate_data_center(self, name=None, operator=None, city=None, tier=None, capacity_mw=None, status=None):
        """Generates a data center facility with capacity, racks, PUE, power, cooling and certs.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``operator`` (default ``None``): Optional operator value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``capacity_mw`` (default ``None``): Optional capacity mw value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``dc_id``, ``dc_code``, ``name``, ``operator``, ``city``, ``region``, ``address``, ``latitude``, ``longitude``, ``tier``, ``total_area_sqm``, ``white_space_sqm``, ``buildings_count``, ``floors``, ``racks_capacity``, ``racks_used``, ``racks_available``, ``rack_utilization_percent``, ``power_capacity_mw``, ``power_used_mw``, ``power_available_mw``, ``power_utilization_percent``, ``pue``, ``pue_target``, ``cooling_type``, ``cooling_capacity_kw``, ``ups_configuration``, ``generator_count``, ``generator_capacity_kw``, ``fuel_storage_hours``, ``battery_runtime_minutes``, ``renewable_energy_percent``, ``solar_capacity_mw``, ``water_usage_m3_day``, ``physical_security``, ``certifications``, ``network_carriers``, ``remote_hands_support``, ``smart_hands_support``, ``opened_year``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Data Center |
        """
        city = city or random.choice(self.CITIES)
        tier = tier or random.choice(self.TIERS)
        if tier not in self.TIERS:
            raise ValueError(f"Unsupported tier '{tier}'")
        operator = operator or random.choice(["Saudi Data Centers", "STC Data Centers", "Mobily Cloud", "Gulf Cloud", "NEOM Data Centers", "Riyadh Colocation", "HyperScale MENA"])
        total_mw = round(float(capacity_mw), 2) if capacity_mw is not None else round(random.uniform(0.5, 120), 2)
        used_mw = round(total_mw * random.uniform(0.35, 0.9), 2)
        area = round(random.uniform(1500, 95000), 1)
        white_space = round(area * random.uniform(0.35, 0.65), 1)
        racks_capacity = int(white_space / random.uniform(3.5, 6.0))
        racks_used = int(racks_capacity * random.uniform(0.35, 0.92))
        pue = round(random.uniform(1.15, 1.75), 2)
        return {
            "dc_id": f"dc_{secrets.token_hex(4)}",
            "dc_code": self._dc_code(),
            "name": name or f"{city} {random.choice(['Hyperscale', 'Cloud', 'Colocation', 'Edge', 'Innovation', 'Campus'])} Data Center {random.randint(1, 9)}",
            "operator": operator,
            "city": city,
            "region": random.choice(["Riyadh", "Makkah", "Eastern Province", "Tabuk", "Madinah", "Asir"]),
            "address": f"{random.choice(['King Fahd Road', 'Industrial City', 'Tech Park', 'Business District'])}, {city}",
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "tier": tier,
            "total_area_sqm": area,
            "white_space_sqm": white_space,
            "buildings_count": random.randint(1, 6),
            "floors": random.randint(1, 8),
            "racks_capacity": racks_capacity,
            "racks_used": racks_used,
            "racks_available": racks_capacity - racks_used,
            "rack_utilization_percent": round(racks_used * 100.0 / max(1, racks_capacity), 1),
            "power_capacity_mw": total_mw,
            "power_used_mw": used_mw,
            "power_available_mw": round(total_mw - used_mw, 2),
            "power_utilization_percent": round(used_mw * 100.0 / max(0.01, total_mw), 1),
            "pue": pue,
            "pue_target": round(random.uniform(1.15, 1.4), 2),
            "cooling_type": random.choice(self.COOLING_TYPES),
            "cooling_capacity_kw": round(total_mw * 1000 * random.uniform(0.9, 1.15), 1),
            "ups_configuration": random.choice(self.UPS_CONFIGS),
            "generator_count": random.randint(2, 12),
            "generator_capacity_kw": random.randint(500, 5000),
            "fuel_storage_hours": random.choice([12, 24, 48, 72]),
            "battery_runtime_minutes": random.choice([5, 10, 15, 20, 30]),
            "renewable_energy_percent": random.choice([0, 5, 10, 20, 30, 50, 100]),
            "solar_capacity_mw": round(random.uniform(0, 30), 2),
            "water_usage_m3_day": round(random.uniform(10, 1200), 1),
            "physical_security": random.choice(["24/7 Guards", "Mantrap", "Biometric Access", "CCTV + Motion", "Armed Security", "Tiered Zones"]),
            "certifications": random.sample(self.CERTIFICATIONS, k=random.randint(1, 4)),
            "network_carriers": random.sample(["STC", "Mobily", "Zain", "AWS Direct Connect", "Google Cloud", "Azure ExpressRoute", "NOF", "Gulf Bridge"], k=random.randint(1, 4)),
            "remote_hands_support": random.choice([True, True, False]),
            "smart_hands_support": random.choice([True, False]),
            "opened_year": random.randint(2010, 2025),
            "status": status or random.choice(["operational", "operational", "operational", "expanding", "maintenance", "planned"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1500))),
        }

    @keyword("Generate Server Rack")
    def generate_server_rack(self, data_center=None, rack_number=None, row=None, rack_type=None, status=None):
        """Generates a server rack with row/position, capacity U, power, cooling and status.

        Arguments:
        - ``data_center`` (default ``None``): Optional data center value; the default or a generated value is used when omitted.
        - ``rack_number`` (default ``None``): Optional rack number value; the default or a generated value is used when omitted.
        - ``row`` (default ``None``): Optional row value; the default or a generated value is used when omitted.
        - ``rack_type`` (default ``None``): Optional rack type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rack_id``, ``rack_code``, ``dc_id``, ``dc_name``, ``city``, ``row``, ``rack_number``, ``rack_type``, ``capacity_u``, ``used_u``, ``available_u``, ``utilization_percent``, ``servers_count``, ``power_capacity_kw``, ``power_used_kw``, ``power_utilization_percent``, ``voltage``, ``pdu_count``, ``pdu_type``, ``cooling_kw``, ``cooling_type``, ``temperature_c``, ``temperature_front_c``, ``temperature_rear_c``, ``humidity_percent``, ``airflow``, ``weight_kg``, ``max_weight_kg``, ``floor_tiles``, ``door_locked``, ``sensor_monitoring``, ``power_strip_used``, ``owned_by``, ``installed_date``, ``last_audit_date``, ``status``.

        Example:
        | ${result}= | Generate Server Rack |
        """
        data_center = data_center or self.generate_data_center()
        rack_type = rack_type or random.choice(self.RACK_TYPES)
        if rack_type not in self.RACK_TYPES:
            rack_type = random.choice(self.RACK_TYPES)
        capacity_u = int(str(rack_type).split("U")[0]) if str(rack_type).split("U")[0].isdigit() else 42
        number = str(rack_number) if rack_number is not None else f"R{random.randint(1, 60):02d}"
        row = row or random.choice(["A", "B", "C", "D", "E", "F", "G", "H"])
        used_u = random.randint(0, capacity_u)
        power_capacity_kw = round(random.uniform(4, 40), 1)
        power_used_kw = round(power_capacity_kw * random.uniform(0.1, 0.95), 1)
        return {
            "rack_id": f"rack_{secrets.token_hex(4)}",
            "rack_code": f"{data_center.get('dc_code', 'DC')}-{row}{number}",
            "dc_id": data_center.get("dc_id"),
            "dc_name": data_center.get("name"),
            "city": data_center.get("city"),
            "row": row,
            "rack_number": number,
            "rack_type": rack_type,
            "capacity_u": capacity_u,
            "used_u": used_u,
            "available_u": capacity_u - used_u,
            "utilization_percent": round(used_u * 100.0 / max(1, capacity_u), 1),
            "servers_count": min(used_u // random.choice([1, 2]), 30),
            "power_capacity_kw": power_capacity_kw,
            "power_used_kw": power_used_kw,
            "power_utilization_percent": round(power_used_kw * 100.0 / max(0.1, power_capacity_kw), 1),
            "voltage": random.choice(["208V", "230V", "400V", "415V"]),
            "pdu_count": random.choice([2, 2, 4]),
            "pdu_type": random.choice(["Metered", "Switched", "Smart", "Basic"]),
            "cooling_kw": round(power_used_kw * random.uniform(0.9, 1.2), 1),
            "cooling_type": data_center.get("cooling_type", random.choice(self.COOLING_TYPES)),
            "temperature_c": round(random.uniform(18.0, 32.0), 1),
            "temperature_front_c": round(random.uniform(19.0, 27.0), 1),
            "temperature_rear_c": round(random.uniform(26.0, 42.0), 1),
            "humidity_percent": round(random.uniform(25.0, 65.0), 1),
            "airflow": random.choice(["Front-to-back", "Back-to-front", "Side-to-side", "Liquid cooled"]),
            "weight_kg": round(used_u * random.uniform(12, 30), 1),
            "max_weight_kg": random.randint(800, 1500),
            "floor_tiles": random.choice(["Perforated", "Solid", "Grated", "Vented"]),
            "door_locked": random.choice([True, True, True, False]),
            "sensor_monitoring": random.choice([True, True, False]),
            "power_strip_used": random.choice([True, False]),
            "owned_by": random.choice(["Colocation Customer", "Operator", "Shared", "Reserved"]),
            "installed_date": (date.today() - timedelta(days=random.randint(30, 1500))).isoformat(),
            "last_audit_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "status": status or random.choice(["active", "active", "active", "in_use", "reserved", "available", "maintenance", "decommissioned"]),
        }

    @keyword("Generate Server")
    def generate_server(self, rack=None, hostname=None, server_type=None, os=None, status=None):
        """Generates a server with hardware specs, rack position, IP, power and lifecycle data.

        Arguments:
        - ``rack`` (default ``None``): Optional rack value; the default or a generated value is used when omitted.
        - ``hostname`` (default ``None``): Optional hostname value; the default or a generated value is used when omitted.
        - ``server_type`` (default ``None``): Optional server type override; a realistic value is chosen when omitted.
        - ``os`` (default ``None``): Optional os value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``server_id``, ``asset_tag``, ``hostname``, ``server_type``, ``manufacturer``, ``model``, ``serial_number``, ``dc_id``, ``dc_name``, ``rack_id``, ``rack_code``, ``rack_unit_position``, ``rack_unit_height``, ``cpu_sockets``, ``cpu_model``, ``cpu_cores``, ``ram_gb``, ``storage_tb``, ``storage_type``, ``gpu_count``, ``gpu_model``, ``network_ports``, ``network_speed_gbps``, ``power_supplies``, ``power_consumed_w``, ``ip_address``, ``management_ip``, ``mac_address``, ``os``, ``hypervisor``, ``virtual_machines``, ``role``, ``environment``, ``owner_team``, ``cpu_utilization_percent``, ``memory_utilization_percent``, ``disk_utilization_percent``, ``installed_date``, ``warranty_end``, ``warranty_active``, ``last_reboot``, ``uptime_days``, ``status``.

        Example:
        | ${result}= | Generate Server |
        """
        rack = rack or self.generate_server_rack()
        server_type = server_type or random.choice(self.SERVER_TYPES)
        if server_type not in self.SERVER_TYPES:
            server_type = random.choice(self.SERVER_TYPES)
        number = random.randint(1, 999)
        hostname = hostname or f"{random.choice(['web', 'db', 'app', 'cache', 'storage', 'gpu', 'net', 'log'])}{number:03d}.{random.choice(['prod', 'dr', 'dev', 'test'])}.internal"
        manufacturer = random.choice(["Dell", "HPE", "Lenovo", "Cisco", "Supermicro", "IBM", "Oracle", "Huawei", "Inspur"])
        model = random.choice(["PowerEdge R760", "ProLiant DL380", "ThinkSystem SR650", "UCS C240", "AS-2124", "FlashSystem", "NVIDIA DGX", "Custom"])
        cpu_cores = random.choice([4, 8, 16, 24, 32, 48, 64, 96, 128])
        ram = random.choice([16, 32, 64, 128, 256, 512, 1024, 2048])
        installed = date.today() - timedelta(days=random.randint(30, 2200))
        warranty_end = installed + timedelta(days=random.choice([1095, 1460, 1825, 2190]))
        rack_u = random.randint(1, int(rack.get("capacity_u", 42)))
        return {
            "server_id": f"srv_{secrets.token_hex(4)}",
            "asset_tag": f"AST-{random.randint(100000, 999999)}",
            "hostname": hostname,
            "server_type": server_type,
            "manufacturer": manufacturer,
            "model": model,
            "serial_number": f"SER-{secrets.token_hex(5).upper()}",
            "dc_id": rack.get("dc_id"),
            "dc_name": rack.get("dc_name"),
            "rack_id": rack.get("rack_id"),
            "rack_code": rack.get("rack_code"),
            "rack_unit_position": rack_u,
            "rack_unit_height": random.choice([1, 2, 2, 4]) if server_type not in ("Mainframe", "Storage Array") else random.choice([4, 8, 12]),
            "cpu_sockets": random.choice([1, 2, 2, 4]) if server_type not in ("Network Switch", "Firewall") else 1,
            "cpu_model": random.choice(["Intel Xeon Silver", "Intel Xeon Gold", "AMD EPYC", "ARM Neoverse", "Apple Silicon", "Proprietary ASIC"]),
            "cpu_cores": cpu_cores,
            "ram_gb": ram,
            "storage_tb": random.choice([0.5, 1, 2, 4, 8, 16, 32, 64, 128, 512]),
            "storage_type": random.choice(["NVMe SSD", "SAS SSD", "SATA SSD", "HDD", "Hybrid", "SAN"]),
            "gpu_count": random.randint(0, 8) if server_type in ("GPU Server", "Rack Server") else 0,
            "gpu_model": random.choice(["NVIDIA H100", "NVIDIA A100", "NVIDIA L40S", "AMD MI300", None]) if random.random() < 0.5 else None,
            "network_ports": random.choice([2, 4, 8, 16, 24, 48]),
            "network_speed_gbps": random.choice([1, 10, 25, 40, 100, 200, 400]),
            "power_supplies": random.choice([1, 2, 2, 4]),
            "power_consumed_w": random.randint(120, 4200),
            "ip_address": f"10.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(2, 254)}",
            "management_ip": f"172.16.{random.randint(0, 255)}.{random.randint(2, 254)}",
            "mac_address": ":".join(f"{random.randint(0, 255):02x}" for _ in range(6)).upper(),
            "os": os or random.choice(["Ubuntu 22.04", "Ubuntu 24.04", "RHEL 9", "Windows Server 2022", "VMware ESXi 8", "Proxmox", "Windows Server 2019", "Rocky Linux 9", "Network OS", "Proprietary"]),
            "hypervisor": random.choice(["VMware", "KVM", "Hyper-V", "Proxmox", "None", "Container Native"]),
            "virtual_machines": random.randint(0, 80),
            "role": random.choice(["Web", "Database", "Application", "Cache", "Storage", "Backup", "Network", "Security", "AI/ML", "Virtualization", "DR"]),
            "environment": random.choice(["Production", "Production", "DR", "Staging", "Development", "Test"]),
            "owner_team": random.choice(["Platform", "Infrastructure", "Database", "Network", "Security", "Data", "Applications"]),
            "cpu_utilization_percent": round(random.uniform(1, 95), 1),
            "memory_utilization_percent": round(random.uniform(5, 95), 1),
            "disk_utilization_percent": round(random.uniform(5, 95), 1),
            "installed_date": installed.isoformat(),
            "warranty_end": warranty_end.isoformat(),
            "warranty_active": warranty_end >= date.today(),
            "last_reboot": self._iso(self._now() - timedelta(days=random.randint(0, 365))),
            "uptime_days": random.randint(0, 1200),
            "status": status or random.choice(["running", "running", "running", "running", "stopped", "maintenance", "decommissioned", "failed"]),
        }

    @keyword("Generate Power Cooling Reading")
    def generate_power_cooling_reading(self, data_center=None, reading_time=None):
        """Generates a data center power/cooling reading with PUE, temperatures, UPS and alerts.

        Arguments:
        - ``data_center`` (default ``None``): Optional data center value; the default or a generated value is used when omitted.
        - ``reading_time`` (default ``None``): Optional reading date/time override.

        Returns:
        Dictionary with keys: ``reading_id``, ``dc_id``, ``dc_code``, ``dc_name``, ``reading_time``, ``total_power_kw``, ``it_load_kw``, ``non_it_load_kw``, ``cooling_power_kw``, ``lighting_power_kw``, ``losses_kw``, ``pue``, ``dcue``, ``wue_l_per_kwh``, ``ups_load_percent``, ``ups_status``, ``generator_status``, ``fuel_level_percent``, ``battery_charge_percent``, ``transformer_load_percent``, ``grid_voltage_kv``, ``frequency_hz``, ``power_factor``, ``temperature_hot_aisle_c``, ``temperature_cold_aisle_c``, ``temperature_outdoor_c``, ``humidity_percent``, ``chilled_water_supply_c``, ``chilled_water_return_c``, ``cooling_units_running``, ``cooling_units_total``, ``alerts``, ``alert_level``, ``energy_cost_hour``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Power Cooling Reading |
        """
        data_center = data_center or self.generate_data_center()
        recorded = reading_time or self._iso(self._now() - timedelta(minutes=random.randint(1, 60)))
        used_mw = float(data_center.get("power_used_mw", random.uniform(0.5, 20)))
        pue = round(random.uniform(1.12, 1.85), 2)
        total_kw = round(used_mw * 1000 * pue, 1)
        it_kw = round(used_mw * 1000, 1)
        cooling_kw = round(total_kw - it_kw, 1)
        hot_temp = round(random.uniform(27.0, 42.0), 1)
        cold_temp = round(random.uniform(18.0, 27.0), 1)
        alerts = []
        if hot_temp > 35:
            alerts.append("High hot aisle temperature")
        if cold_temp > 27 or cold_temp < 18:
            alerts.append("Cold aisle temperature out of range")
        if pue > 1.7:
            alerts.append("PUE above target")
        return {
            "reading_id": f"pcr_{secrets.token_hex(4)}",
            "dc_id": data_center.get("dc_id"),
            "dc_code": data_center.get("dc_code"),
            "dc_name": data_center.get("name"),
            "reading_time": recorded,
            "total_power_kw": total_kw,
            "it_load_kw": it_kw,
            "non_it_load_kw": cooling_kw,
            "cooling_power_kw": round(cooling_kw * random.uniform(0.45, 0.7), 1),
            "lighting_power_kw": round(total_kw * random.uniform(0.01, 0.03), 1),
            "losses_kw": round(total_kw * random.uniform(0.03, 0.08), 1),
            "pue": pue,
            "dcue": round(random.uniform(0.9, 1.5), 2),
            "wue_l_per_kwh": round(random.uniform(0.1, 2.8), 2),
            "ups_load_percent": round(random.uniform(20, 95), 1),
            "ups_status": random.choice(["online", "online", "online", "battery", "bypass", "fault"]),
            "generator_status": random.choice(["standby", "standby", "standby", "running", "fault"]),
            "fuel_level_percent": round(random.uniform(45, 100), 1),
            "battery_charge_percent": round(random.uniform(85, 100), 1),
            "transformer_load_percent": round(random.uniform(25, 95), 1),
            "grid_voltage_kv": round(random.choice([11.0, 13.8, 33.0]) * random.uniform(0.97, 1.03), 2),
            "frequency_hz": round(random.uniform(49.9, 50.1), 2),
            "power_factor": round(random.uniform(0.92, 1.0), 2),
            "temperature_hot_aisle_c": hot_temp,
            "temperature_cold_aisle_c": cold_temp,
            "temperature_outdoor_c": round(random.uniform(12, 48), 1),
            "humidity_percent": round(random.uniform(20, 70), 1),
            "chilled_water_supply_c": round(random.uniform(6.0, 14.0), 1),
            "chilled_water_return_c": round(random.uniform(12.0, 22.0), 1),
            "cooling_units_running": random.randint(1, 20),
            "cooling_units_total": random.randint(2, 24),
            "alerts": alerts,
            "alert_level": "critical" if len(alerts) >= 2 else ("warning" if alerts else "normal"),
            "energy_cost_hour": round(total_kw * random.uniform(0.18, 0.42), 2),
            "currency": "SAR",
            "status": random.choice(["normal", "normal", "normal", "warning", "critical"]),
        }

    @keyword("Generate Capacity Plan")
    def generate_capacity_plan(self, data_center=None, quarter=None, growth_percent=None, status=None):
        """Generates a data center capacity plan with current/projected utilization and budget.

        Arguments:
        - ``data_center`` (default ``None``): Optional data center value; the default or a generated value is used when omitted.
        - ``quarter`` (default ``None``): Optional quarter value; the default or a generated value is used when omitted.
        - ``growth_percent`` (default ``None``): Optional growth percent value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_number``, ``dc_id``, ``dc_code``, ``dc_name``, ``quarter``, ``planning_horizon_months``, ``current_racks_used``, ``racks_capacity``, ``current_rack_utilization_percent``, ``growth_percent``, ``projected_racks_used``, ``racks_to_add``, ``current_power_used_mw``, ``power_capacity_mw``, ``projected_power_used_mw``, ``power_headroom_mw``, ``power_additional_needed_mw``, ``cooling_headroom_kw``, ``network_headroom_gbps``, ``bottleneck``, ``budget_required``, ``currency``, ``funding_status``, ``risk_level``, ``recommended_actions``, ``approved_by``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Capacity Plan |
        """
        data_center = data_center or self.generate_data_center()
        quarter = quarter or f"Q{random.randint(1, 4)} {date.today().year + random.choice([0, 1])}"
        growth = float(growth_percent) if growth_percent is not None else round(random.uniform(5, 45), 1)
        racks_capacity = int(data_center.get("racks_capacity", 500))
        racks_used = int(data_center.get("racks_used", racks_capacity * 0.6))
        racks_projected = min(racks_capacity, int(racks_used * (1 + growth / 100.0)))
        power_capacity = float(data_center.get("power_capacity_mw", 10))
        power_used = float(data_center.get("power_used_mw", power_capacity * 0.6))
        power_projected = round(min(power_capacity, power_used * (1 + growth / 100.0)), 2)
        racks_needed = max(0, racks_projected - racks_used)
        budget = round(racks_needed * random.uniform(15000, 65000) + max(0.0, power_projected - power_used) * random.uniform(800000, 1800000), 2)
        return {
            "plan_id": f"cap_{secrets.token_hex(4)}",
            "plan_number": f"CAP-{random.randint(1000, 9999)}",
            "dc_id": data_center.get("dc_id"),
            "dc_code": data_center.get("dc_code"),
            "dc_name": data_center.get("name"),
            "quarter": quarter,
            "planning_horizon_months": random.choice([3, 6, 12, 24]),
            "current_racks_used": racks_used,
            "racks_capacity": racks_capacity,
            "current_rack_utilization_percent": round(racks_used * 100.0 / max(1, racks_capacity), 1),
            "growth_percent": growth,
            "projected_racks_used": racks_projected,
            "racks_to_add": racks_needed,
            "current_power_used_mw": power_used,
            "power_capacity_mw": power_capacity,
            "projected_power_used_mw": power_projected,
            "power_headroom_mw": round(power_capacity - power_used, 2),
            "power_additional_needed_mw": round(max(0.0, power_projected - power_used), 2),
            "cooling_headroom_kw": round(random.uniform(0, 5000), 1),
            "network_headroom_gbps": round(random.uniform(0, 800), 1),
            "bottleneck": random.choice(["Power", "Cooling", "Rack space", "Network", "None"]),
            "budget_required": budget,
            "currency": "SAR",
            "funding_status": random.choice(["approved", "approved", "requested", "pending", "rejected"]),
            "risk_level": random.choice(["low", "low", "medium", "high"]) if racks_needed else "low",
            "recommended_actions": random.sample(["Order new racks", "Upgrade UPS", "Add cooling unit", "Expand PDU capacity", "Increase network uplinks", "Review power contracts", "Consolidate workloads"], k=random.randint(1, 4)),
            "approved_by": self._person() if random.random() < 0.5 else None,
            "status": status or random.choice(["draft", "review", "approved", "approved", "active", "archived"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 60))),
        }

    @keyword("Generate Maintenance Window")
    def generate_maintenance_window(self, data_center=None, equipment=None, maintenance_type=None, days_ahead=None, hours=None, status=None):
        """Generates a data center maintenance window with schedule, risk, impact and approval.

        Arguments:
        - ``data_center`` (default ``None``): Optional data center value; the default or a generated value is used when omitted.
        - ``equipment`` (default ``None``): Optional pool equipment dictionary used to link repair fields.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``window_id``, ``window_number``, ``dc_id``, ``dc_code``, ``dc_name``, ``equipment``, ``maintenance_type``, ``description``, ``start_at``, ``end_at``, ``duration_hours``, ``planned_date``, ``start_time``, ``risk_level``, ``service_impact``, ``redundancy_maintained``, ``affected_systems``, ``vendor``, ``technicians``, ``planned_by``, ``approved_by``, ``customer_notification_required``, ``customer_notified``, ``emergency_contact``, ``rollback_plan``, ``actual_start``, ``actual_end``, ``overran_minutes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Maintenance Window |
        """
        data_center = data_center or self.generate_data_center()
        equipment = equipment or random.choice(["UPS A", "UPS B", "Chiller 1", "CRAC Unit 3", "Generator 2", "PDU Row A", "Network Core Switch", "Fire Suppression System", "Cooling Tower", "BMS Controller"])
        maintenance_type = maintenance_type or random.choice(["Preventive Maintenance", "Firmware Upgrade", "Battery Test", "Generator Load Test", "Cooling System Service", "Switch Upgrade", "Cable Replacement", "Inspection", "Patch/Repair"])
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([1, 2, 3, 5, 7, 14]))
        start_hour = random.choice([0, 1, 2, 3, 4, 22, 23])
        duration = float(hours) if hours is not None else random.choice([1, 2, 3, 4, 6, 8])
        start_dt = datetime(day.year, day.month, day.day, start_hour, 0, tzinfo=timezone.utc)
        return {
            "window_id": f"mw_{secrets.token_hex(4)}",
            "window_number": f"MW-{day.year}-{random.randint(10000, 99999)}",
            "dc_id": data_center.get("dc_id"),
            "dc_code": data_center.get("dc_code"),
            "dc_name": data_center.get("name"),
            "equipment": equipment,
            "maintenance_type": maintenance_type,
            "description": f"{maintenance_type} on {equipment} at {data_center.get('name')}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(hours=duration)),
            "duration_hours": duration,
            "planned_date": day.isoformat(),
            "start_time": f"{start_hour:02d}:00",
            "risk_level": random.choice(["low", "low", "moderate", "high"]),
            "service_impact": random.choice(["No downtime (redundant path)", "No downtime", "Degraded redundancy", "Partial downtime", "Full downtime"]),
            "redundancy_maintained": random.choice([True, True, False]),
            "affected_systems": random.sample(["Customer racks", "Network", "Cooling", "Power", "Security", "BMS", "Fire system"], k=random.randint(1, 4)),
            "vendor": random.choice(["In-house Facilities", "Schneider Electric", "Vertiv", "Eaton", "ABB", "Cisco", "Honeywell", "Carrier"]),
            "technicians": random.randint(1, 12),
            "planned_by": self._person(),
            "approved_by": self._person() if random.random() < 0.7 else None,
            "customer_notification_required": random.choice([True, True, False]),
            "customer_notified": random.choice([True, False]),
            "emergency_contact": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "rollback_plan": random.choice(["Restore previous configuration", "Switch to redundant path", "Cancel and reschedule", "Use backup generator", "Revert firmware", "Not applicable"]),
            "actual_start": None,
            "actual_end": None,
            "overran_minutes": 0,
            "status": status or random.choice(["draft", "submitted", "approved", "approved", "completed", "completed", "in_progress", "cancelled", "deferred"]),
            "notes": random.choice(["", "Notify customers 48h in advance", "Keep vendor on standby", "Verify redundancy before start", "Monitor temperatures during work"]),
        }

    @keyword("Generate Access Request")
    def generate_access_request(self, data_center=None, visitor_name=None, company=None, purpose=None, days_from_now=None, status=None):
        """Generates a data center access request with area, escort, badge and approval.

        Arguments:
        - ``data_center`` (default ``None``): Optional data center value; the default or a generated value is used when omitted.
        - ``visitor_name`` (default ``None``): Optional visitor name override.
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``purpose`` (default ``None``): Optional purpose value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``request_number``, ``dc_id``, ``dc_code``, ``dc_name``, ``visitor_name``, ``company``, ``visitor_phone``, ``visitor_id_number``, ``purpose``, ``access_date``, ``start_time``, ``end_time``, ``duration_hours``, ``areas_requested``, ``rack_access``, ``escort_required``, ``escort_name``, ``badge_type``, ``badge_number``, ``tools_allowed``, ``safety_briefing_completed``, ``nda_signed``, ``background_check``, ``approved_by``, ``checked_in_at``, ``checked_out_at``, ``badge_returned``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Access Request |
        """
        data_center = data_center or self.generate_data_center()
        visitor_name = visitor_name or self._person()
        purpose = purpose or random.choice(["Server installation", "Hardware maintenance", "Cable patching", "Inspection", "Audit", "Tour", "Decommission server", "Network upgrade", "Vendor support"])
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5]))
        start_hour = random.randint(8, 17)
        duration = random.choice([1, 2, 3, 4, 6, 8])
        return {
            "request_id": f"dar_{secrets.token_hex(4)}",
            "request_number": f"ACC-{day.year}-{random.randint(100000, 999999)}",
            "dc_id": data_center.get("dc_id"),
            "dc_code": data_center.get("dc_code"),
            "dc_name": data_center.get("name"),
            "visitor_name": visitor_name,
            "company": company or random.choice(["Dell", "HPE", "Cisco", "Customer Company", "Contractor", "Auditor", "Internal Team"]),
            "visitor_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "visitor_id_number": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "purpose": purpose,
            "access_date": day.isoformat(),
            "start_time": f"{start_hour:02d}:00",
            "end_time": f"{start_hour + duration:02d}:00",
            "duration_hours": duration,
            "areas_requested": random.sample(["Data Hall 1", "Data Hall 2", "Network Room", "Power Room", "Cooling Plant", "Storage Room", "Loading Dock", "Meeting Room"], k=random.randint(1, 3)),
            "rack_access": random.sample(["A01", "A02", "B12", "C05", "D08", "E03", "F10"], k=random.randint(1, 3)),
            "escort_required": random.choice([True, True, False]),
            "escort_name": self._person() if random.random() < 0.8 else None,
            "badge_type": random.choice(["Visitor Badge", "Vendor Badge", "Temporary Contractor", "Escorted Visitor", "Day Pass"]),
            "badge_number": f"B-{random.randint(10000, 99999)}",
            "tools_allowed": random.sample(["Laptop", "Screwdriver set", "Console cable", "Spare server part", "Tester", "Camera", "None"], k=random.randint(1, 3)),
            "safety_briefing_completed": random.choice([True, True, True, False]),
            "nda_signed": random.choice([True, True, True, False]),
            "background_check": random.choice([True, True, False]),
            "approved_by": self._person() if random.random() < 0.7 else None,
            "checked_in_at": self._iso(self._now() - timedelta(hours=random.randint(1, 8))) if status in ("checked_in", "checked_out", "completed") else None,
            "checked_out_at": self._iso(self._now() - timedelta(hours=random.randint(0, 2))) if status in ("checked_out", "completed") else None,
            "badge_returned": random.choice([True, True, False]) if status in ("checked_out", "completed") else None,
            "status": status or random.choice(["submitted", "pending_approval", "approved", "approved", "checked_in", "completed", "denied", "cancelled", "no_show"]),
            "notes": random.choice(["", "Customer escort required", "Bring ID for security", "Access to hot aisle only", "No photography", "Escort from lobby"]),
        }

    @keyword("Generate Incident Ticket")
    def generate_incident_ticket(self, data_center=None, incident_type=None, severity=None, status=None):
        """Generates a data center incident ticket with timeline, impact, root cause and postmortem.

        Arguments:
        - ``data_center`` (default ``None``): Optional data center value; the default or a generated value is used when omitted.
        - ``incident_type`` (default ``None``): Optional incident type override; a realistic value is chosen when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``ticket_number``, ``dc_id``, ``dc_code``, ``dc_name``, ``title``, ``incident_type``, ``severity``, ``priority``, ``description``, ``started_at``, ``detected_at``, ``detected_by``, ``acknowledged_at``, ``resolved_at``, ``downtime_minutes``, ``affected_systems``, ``affected_customers``, ``affected_racks``, ``revenue_impact``, ``currency``, ``root_cause``, ``resolution``, ``workaround_applied``, ``customer_notified``, ``regulatory_report_required``, ``postmortem_required``, ``postmortem_completed``, ``assigned_team``, ``incident_commander``, ``status``.

        Example:
        | ${result}= | Generate Incident Ticket |
        """
        data_center = data_center or self.generate_data_center()
        incident_type = incident_type or random.choice(self.INCIDENT_TYPES)
        if incident_type not in self.INCIDENT_TYPES:
            incident_type = random.choice(self.INCIDENT_TYPES)
        severity = severity or random.choice(["sev3", "sev3", "sev2", "sev2", "sev1", "sev4"])
        started = self._now() - timedelta(hours=random.randint(1, 72))
        detected = started + timedelta(minutes=random.randint(1, 30))
        duration_minutes = random.randint(5, 480)
        resolved = detected + timedelta(minutes=duration_minutes) if status in ("resolved", "closed", "postmortem") else None
        critical = severity in ("sev1", "sev2")
        return {
            "incident_id": f"dci_{secrets.token_hex(5)}",
            "ticket_number": f"DCINC-{started.year}-{random.randint(10000, 99999)}",
            "dc_id": data_center.get("dc_id"),
            "dc_code": data_center.get("dc_code"),
            "dc_name": data_center.get("name"),
            "title": f"{incident_type} at {data_center.get('name')}",
            "incident_type": incident_type,
            "severity": severity,
            "priority": "P1" if severity == "sev1" else ("P2" if severity == "sev2" else ("P3" if severity == "sev3" else "P4")),
            "description": f"{incident_type} detected in {random.choice(['Data Hall 1', 'Data Hall 2', 'Power Room', 'Cooling Plant', 'Network Room'])}.",
            "started_at": self._iso(started),
            "detected_at": self._iso(detected),
            "detected_by": random.choice(["Monitoring Alert", "Customer Report", "Security", "Facilities Team", "BMS", "Fire Panel", "Network Monitoring"]),
            "acknowledged_at": self._iso(detected + timedelta(minutes=random.randint(1, 10))),
            "resolved_at": self._iso(resolved) if resolved else None,
            "downtime_minutes": duration_minutes if resolved else None,
            "affected_systems": random.sample(["Power", "Cooling", "Network", "Customer racks", "Security", "Fire suppression", "BMS", "Storage", "Applications"], k=random.randint(1, 4)),
            "affected_customers": random.randint(0, 500) if critical else random.randint(0, 20),
            "affected_racks": random.randint(0, 200) if critical else random.randint(0, 20),
            "revenue_impact": round(random.uniform(0, 1500000), 2) if critical else 0.0,
            "currency": "SAR",
            "root_cause": random.choice(["Equipment failure", "Human error", "Power disturbance", "Cooling leak", "Software bug", "Firmware defect", "Physical damage", "Security breach", "Weather event", "Under investigation"]),
            "resolution": random.choice(["Failed component replaced", "Load shifted to redundant system", "System restarted", "Cooling restored", "Power switched to UPS", "Network path rerouted", "Temporary fix applied", "Pending vendor repair"]),
            "workaround_applied": random.choice([True, True, False]),
            "customer_notified": random.choice([True, True, False]),
            "regulatory_report_required": critical and incident_type in ("Power Outage", "Fire Suppression", "Security Breach") and random.choice([True, False]),
            "postmortem_required": critical,
            "postmortem_completed": random.choice([True, False]) if critical else False,
            "assigned_team": random.choice(["Facilities", "Network", "Power", "Cooling", "Security", "Platform", "Hardware Support"]),
            "incident_commander": self._person(),
            "status": status or random.choice(["open", "investigating", "mitigated", "resolved", "resolved", "closed", "postmortem", "monitoring"]),
        }
