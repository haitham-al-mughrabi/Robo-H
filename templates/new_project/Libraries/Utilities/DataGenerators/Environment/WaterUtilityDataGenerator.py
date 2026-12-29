import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class WaterUtilityDataGenerator:
    """
    Robot Framework library for water-utility test data: reservoirs, pump
    stations, pipe segments, pressure readings and leak reports.

    Examples:
    | ${reservoir}= | Generate Reservoir |
    | ${leak}= | Generate Leak Report |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina", "Abha", "Tabuk"]
    RESERVOIR_STATUSES = ["operational", "operational", "operational", "maintenance", "offline"]
    PUMP_STATUSES = ["running", "running", "running", "standby", "fault", "maintenance"]
    PIPE_MATERIALS = ["Ductile Iron", "HDPE", "PVC", "Steel", "Concrete", "Cast Iron"]
    PIPE_TYPES = ["Transmission", "Distribution", "Trunk", "Service", "Fire"]
    LEAK_SEVERITIES = ["minor", "moderate", "major", "critical"]
    LEAK_STATUSES = ["reported", "dispatched", "repairing", "repaired", "closed"]
    LEAK_CAUSES = ["Corrosion", "Joint failure", "Ground movement", "Third-party damage", "Pressure surge", "Aging pipe", "Unknown"]
    WATER_TYPES = ["Potable", "Treated", "Raw", "Recycled"]
    ZONES = ["North", "South", "East", "West", "Central", "Industrial"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Water Zones")
    def get_water_zones(self):
        """Returns supported network zones.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Water Zones |
        """
        return list(self.ZONES)

    @keyword("Get Pipe Materials")
    def get_pipe_materials(self):
        """Returns supported pipe materials.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pipe Materials |
        """
        return list(self.PIPE_MATERIALS)

    @keyword("Generate Reservoir")
    def generate_reservoir(self, name=None, city=None, status=None):
        """Generates a water reservoir/tank record.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``reservoir_id``, ``name``, ``city``, ``zone``, ``water_type``, ``capacity_m3``, ``current_volume_m3``, ``level_percent``, ``max_level_percent``, ``min_level_percent``, ``status``, ``last_inspection``, ``location``, ``lat``, ``lon``.

        Example:
        | ${result}= | Generate Reservoir |
        """
        city = city or random.choice(self.CITIES)
        capacity = random.randint(5000, 500000)
        level = round(random.uniform(20, 95), 1)
        return {
            "reservoir_id": f"res_{secrets.token_hex(4)}",
            "name": name or f"{city} {random.choice(['North', 'South', 'East', 'Central'])} Reservoir",
            "city": city,
            "zone": random.choice(self.ZONES),
            "water_type": random.choice(self.WATER_TYPES),
            "capacity_m3": capacity,
            "current_volume_m3": round(capacity * level / 100.0, 1),
            "level_percent": level,
            "max_level_percent": 100.0,
            "min_level_percent": 20.0,
            "status": status or random.choice(self.RESERVOIR_STATUSES),
            "last_inspection": (date.today() - timedelta(days=random.randint(1, 180))).isoformat(),
            "location": {"lat": round(random.uniform(24.5, 25.0), 5), "lon": round(random.uniform(46.5, 47.0), 5)},
        }

    @keyword("Generate Pump Station")
    def generate_pump_station(self, city=None, reservoir=None):
        """Generates a water pump station with pump status.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``reservoir`` (default ``None``): Optional reservoir value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``station_id``, ``name``, ``city``, ``reservoir_id``, ``pumps_total``, ``pumps_running``, ``flow_m3h``, ``outlet_pressure_bar``, ``power_kw``, ``status``, ``operator``, ``updated_at``.

        Example:
        | ${result}= | Generate Pump Station |
        """
        city = city or random.choice(self.CITIES)
        reservoir = reservoir or self.generate_reservoir(city=city)
        pumps = random.randint(2, 8)
        running = random.randint(0, pumps)
        return {
            "station_id": f"pmp_{secrets.token_hex(4)}",
            "name": f"{city} Pump Station {random.randint(1, 20)}",
            "city": city,
            "reservoir_id": reservoir.get("reservoir_id"),
            "pumps_total": pumps,
            "pumps_running": running,
            "flow_m3h": round(random.uniform(100, 5000) * running, 1),
            "outlet_pressure_bar": round(random.uniform(2.0, 8.5), 2),
            "power_kw": round(random.uniform(10, 600) * running, 1),
            "status": random.choice(self.PUMP_STATUSES),
            "operator": f"op_{secrets.token_hex(3)}",
            "updated_at": self._iso(self._now()),
        }

    @keyword("Generate Pipe Segment")
    def generate_pipe_segment(self, city=None, pipe_type=None, material=None):
        """Generates a water-network pipe segment.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``pipe_type`` (default ``None``): Optional pipe type override; a realistic value is chosen when omitted.
        - ``material`` (default ``None``): Optional recyclable material override.

        Returns:
        Dictionary with keys: ``segment_id``, ``city``, ``pipe_type``, ``material``, ``diameter_mm``, ``length_m``, ``install_year``, ``age_years``, ``maximum_pressure_bar``, ``flow_m3h``, ``status``, ``start_node``, ``end_node``.

        Example:
        | ${result}= | Generate Pipe Segment |
        """
        pipe_type = pipe_type or random.choice(self.PIPE_TYPES)
        material = material or random.choice(self.PIPE_MATERIALS)
        diameter = random.choice([50, 100, 150, 200, 300, 400, 500, 600, 800, 1000])
        length = random.randint(20, 2500)
        install_year = random.randint(1975, 2025)
        return {
            "segment_id": f"pip_{secrets.token_hex(5)}",
            "city": city or random.choice(self.CITIES),
            "pipe_type": pipe_type,
            "material": material,
            "diameter_mm": diameter,
            "length_m": length,
            "install_year": install_year,
            "age_years": date.today().year - install_year,
            "maximum_pressure_bar": round(random.uniform(6, 16), 1),
            "flow_m3h": round(random.uniform(0, 1200), 1),
            "status": random.choice(["active", "active", "active", "under_repair", "abandoned"]),
            "start_node": f"N{random.randint(1000, 9999)}",
            "end_node": f"N{random.randint(1000, 9999)}",
        }

    @keyword("Generate Pressure Reading")
    def generate_pressure_reading(self, segment=None, pressure_bar=None):
        """Generates a pipe pressure reading with threshold status.

        Arguments:
        - ``segment`` (default ``None``): Optional segment value; the default or a generated value is used when omitted.
        - ``pressure_bar`` (default ``None``): Optional pressure bar value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``reading_id``, ``segment_id``, ``node``, ``pressure_bar``, ``low_limit_bar``, ``high_limit_bar``, ``status``, ``flow_m3h``, ``measured_at``.

        Example:
        | ${result}= | Generate Pressure Reading |
        """
        segment = segment or self.generate_pipe_segment()
        value = round(float(pressure_bar), 2) if pressure_bar is not None else round(random.uniform(1.5, 9.5), 2)
        low_limit = 1.5
        high_limit = float(segment.get("maximum_pressure_bar", 10.0))
        status = "normal" if low_limit <= value <= high_limit else ("low" if value < low_limit else "high")
        return {
            "reading_id": f"prs_{secrets.token_hex(4)}",
            "segment_id": segment.get("segment_id"),
            "node": random.choice([segment.get("start_node"), segment.get("end_node")]),
            "pressure_bar": value,
            "low_limit_bar": low_limit,
            "high_limit_bar": high_limit,
            "status": status,
            "flow_m3h": round(random.uniform(0, 1200), 1),
            "measured_at": self._iso(self._now()),
        }

    @keyword("Generate Leak Report")
    def generate_leak_report(self, segment=None, severity=None, status=None):
        """Generates a water-leak report with estimated loss and repair data.

        Arguments:
        - ``segment`` (default ``None``): Optional segment value; the default or a generated value is used when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``leak_id``, ``segment_id``, ``city``, ``location``, ``severity``, ``status``, ``reported_at``, ``reported_by``, ``cause``, ``estimated_hourly_loss_m3``, ``total_loss_m3``, ``repair_crew``, ``repaired_at``, ``priority``.

        Example:
        | ${result}= | Generate Leak Report |
        """
        segment = segment or self.generate_pipe_segment()
        severity = severity or random.choice(self.LEAK_SEVERITIES)
        if severity not in self.LEAK_SEVERITIES:
            raise ValueError(f"Unsupported severity '{severity}'")
        reported = self._now() - timedelta(hours=random.randint(1, 200))
        rates = {"minor": (0.5, 5), "moderate": (5, 25), "major": (25, 120), "critical": (120, 500)}
        low, high = rates[severity]
        hourly_loss = round(random.uniform(low, high), 2)
        return {
            "leak_id": f"leak_{secrets.token_hex(5)}",
            "segment_id": segment.get("segment_id"),
            "city": segment.get("city"),
            "location": f"{segment.get('city', 'Riyadh')} {random.choice(self.ZONES)} Zone",
            "severity": severity,
            "status": status or random.choice(self.LEAK_STATUSES),
            "reported_at": self._iso(reported),
            "reported_by": random.choice(["Citizen", "Sensor", "Field Crew", "SCADA Alarm"]),
            "cause": random.choice(self.LEAK_CAUSES),
            "estimated_hourly_loss_m3": hourly_loss,
            "total_loss_m3": round(hourly_loss * random.uniform(1, 48), 1),
            "repair_crew": f"crew_{secrets.token_hex(3)}",
            "repaired_at": self._iso(reported + timedelta(hours=random.randint(1, 72))) if random.random() < 0.6 else None,
            "priority": random.choice(["low", "medium", "high", "critical"]),
        }

    @keyword("Generate Water Consumption Bill")
    def generate_water_consumption_bill(self, customer_id=None, consumption_m3=None, tariff=None):
        """Generates a water bill with tiered pricing, VAT and total.

        Arguments:
        - ``customer_id`` (default ``None``): Optional customer identifier; generated when omitted.
        - ``consumption_m3`` (default ``None``): Optional consumption m3 value; the default or a generated value is used when omitted.
        - ``tariff`` (default ``None``): Optional tariff value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``bill_id``, ``invoice_number``, ``customer_id``, ``meter_id``, ``consumption_m3``, ``tariff``, ``breakdown``, ``subtotal``, ``vat_amount``, ``total``, ``currency``, ``period_start``, ``period_end``, ``due_date``, ``status``.

        Example:
        | ${result}= | Generate Water Consumption Bill |
        """
        consumption = round(float(consumption_m3), 2) if consumption_m3 is not None else round(random.uniform(5, 300), 2)
        tiers = [(0, 10, 0.10), (10, 30, 0.25), (30, 100, 0.45), (100, None, 0.75)]
        subtotal = 0.0
        remaining = consumption
        breakdown = []
        for low, high, rate in tiers:
            if remaining <= 0:
                break
            span = 10 if high is None else max(0, high - max(low, 0))
            if high is None:
                span = remaining
            take = min(remaining, span)
            amount = round(take * rate, 2)
            subtotal += amount
            breakdown.append({"tier": f"{low}-{high if high is not None else 'inf'}", "m3": round(take, 2), "rate": rate, "amount": amount})
            remaining = round(remaining - take, 2)
        subtotal = round(subtotal, 2)
        vat = round(subtotal * 0.15, 2)
        return {
            "bill_id": f"wbill_{secrets.token_hex(5)}",
            "invoice_number": f"WB-{date.today().year}-{random.randint(100000, 999999)}",
            "customer_id": customer_id or f"cus_{secrets.token_hex(4)}",
            "meter_id": f"MTR-{secrets.token_hex(4).upper()}",
            "consumption_m3": consumption,
            "tariff": tariff or random.choice(["Residential", "Commercial", "Industrial", "Government"]),
            "breakdown": breakdown,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "period_start": (date.today() - timedelta(days=30)).isoformat(),
            "period_end": date.today().isoformat(),
            "due_date": (date.today() + timedelta(days=14)).isoformat(),
            "status": random.choice(["unpaid", "paid", "paid", "overdue"]),
        }
