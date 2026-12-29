import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class WasteManagementDataGenerator:
    """
    Robot Framework library for waste-management test data: bins, collection
    routes, pickups, recycling records, disposal facilities and complaints.

    Examples:
    | ${bin}= | Generate Waste Bin |
    | ${pickup}= | Generate Collection Event | bin=${bin} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    WASTE_TYPES = ["General", "Recyclable", "Organic", "Electronic", "Medical", "Hazardous", "Construction"]
    BIN_SIZES = [120, 240, 360, 1100, 2400]
    BIN_STATUSES = ["active", "active", "active", "full", "damaged", "removed"]
    COLLECTION_STATUSES = ["scheduled", "in_progress", "completed", "completed", "missed", "skipped"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel"]
    FACILITY_TYPES = ["Landfill", "Recycling Center", "Composting Plant", "Incinerator", "Transfer Station"]
    COMPLAINT_CATEGORIES = ["Missed Pickup", "Overflowing Bin", "Bad Odor", "Damaged Bin", "Illegal Dumping", "Noise"]
    COMPLAINT_STATUSES = ["new", "assigned", "in_progress", "resolved", "closed"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Waste Types")
    def get_waste_types(self):
        """Returns supported waste types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Waste Types |
        """
        return list(self.WASTE_TYPES)

    @keyword("Get Bin Statuses")
    def get_bin_statuses(self):
        """Returns supported bin statuses.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bin Statuses |
        """
        return list(self.BIN_STATUSES)

    @keyword("Generate Waste Bin")
    def generate_waste_bin(self, waste_type=None, city=None, district=None):
        """Generates a waste bin with capacity and fill level.

        Arguments:
        - ``waste_type`` (default ``None``): Optional waste type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``district`` (default ``None``): Optional district value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``bin_id``, ``rfid_tag``, ``waste_type``, ``capacity_liters``, ``fill_level_percent``, ``city``, ``district``, ``location``, ``status``, ``last_emptied_at``, ``lat``, ``lon``.

        Example:
        | ${result}= | Generate Waste Bin |
        """
        waste_type = waste_type or random.choice(self.WASTE_TYPES)
        if waste_type not in self.WASTE_TYPES:
            raise ValueError(f"Unsupported waste_type '{waste_type}'")
        city = city or random.choice(self.CITIES)
        capacity = random.choice(self.BIN_SIZES)
        fill = random.randint(0, 100)
        return {
            "bin_id": f"bin_{secrets.token_hex(5)}",
            "rfid_tag": f"RFID-{secrets.token_hex(6).upper()}",
            "waste_type": waste_type,
            "capacity_liters": capacity,
            "fill_level_percent": fill,
            "city": city,
            "district": district or random.choice(self.DISTRICTS),
            "location": {"lat": round(random.uniform(24.5, 25.0), 5), "lon": round(random.uniform(46.5, 47.0), 5)},
            "status": "full" if fill >= 85 else random.choice(self.BIN_STATUSES),
            "last_emptied_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
        }

    @keyword("Generate Collection Route")
    def generate_collection_route(self, city=None, waste_type=None, stop_count=None):
        """Generates a waste-collection route with ordered stops.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``waste_type`` (default ``None``): Optional waste type override; a realistic value is chosen when omitted.
        - ``stop_count`` (default ``None``): Optional number of stop items; randomized when omitted.

        Returns:
        Dictionary with keys: ``route_id``, ``route_code``, ``city``, ``waste_type``, ``stops``, ``stop_count``, ``distance_km``, ``estimated_duration_minutes``, ``assigned_truck``, ``start_time``, ``status``.

        Example:
        | ${result}= | Generate Collection Route |
        """
        city = city or random.choice(self.CITIES)
        waste_type = waste_type or random.choice(self.WASTE_TYPES)
        count = int(stop_count) if stop_count is not None else random.randint(5, 30)
        stops = [
            {
                "sequence": index + 1,
                "bin_id": f"bin_{secrets.token_hex(4)}",
                "district": random.choice(self.DISTRICTS),
            }
            for index in range(count)
        ]
        return {
            "route_id": f"rte_{secrets.token_hex(4)}",
            "route_code": f"{city[:3].upper()}-{waste_type[:3].upper()}-{random.randint(1, 999):03d}",
            "city": city,
            "waste_type": waste_type,
            "stops": stops,
            "stop_count": count,
            "distance_km": round(random.uniform(5, 120), 1),
            "estimated_duration_minutes": count * random.randint(3, 8),
            "assigned_truck": f"TRK-{random.randint(100, 999)}",
            "start_time": random.choice(["05:00", "06:00", "07:00", "22:00"]),
            "status": random.choice(["active", "active", "completed", "suspended"]),
        }

    @keyword("Generate Collection Event")
    def generate_collection_event(self, waste_bin=None, route=None, status=None):
        """Generates a bin collection/pickup event with weight.

        Arguments:
        - ``waste_bin`` (default ``None``): Optional waste bin value; the default or a generated value is used when omitted.
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``pickup_id``, ``bin_id``, ``route_id``, ``waste_type``, ``scheduled_at``, ``collected_at``, ``status``, ``weight_kg``, ``truck_id``, ``driver``, ``notes``.

        Example:
        | ${result}= | Generate Collection Event |
        """
        waste_bin = waste_bin or self.generate_waste_bin()
        route = route or self.generate_collection_route(city=waste_bin.get("city"))
        status = status or random.choice(self.COLLECTION_STATUSES)
        collected_at = self._now() - timedelta(hours=random.randint(1, 100))
        full_kg = round(float(waste_bin.get("capacity_liters", 240)) * random.uniform(0.12, 0.35), 1)
        weight_kg = round(full_kg * float(waste_bin.get("fill_level_percent", 60)) / 100.0, 1) if status == "completed" else 0.0
        return {
            "pickup_id": f"pck_{secrets.token_hex(5)}",
            "bin_id": waste_bin.get("bin_id"),
            "route_id": route.get("route_id"),
            "waste_type": waste_bin.get("waste_type"),
            "scheduled_at": self._iso(collected_at - timedelta(hours=1)),
            "collected_at": self._iso(collected_at) if status == "completed" else None,
            "status": status,
            "weight_kg": weight_kg,
            "truck_id": route.get("assigned_truck"),
            "driver": f"drv_{secrets.token_hex(3)}",
            "notes": random.choice(["", "Bin blocked", "Contaminated load", "Access issue", ""]),
        }

    @keyword("Generate Recycling Record")
    def generate_recycling_record(self, facility=None, material=None):
        """Generates a recycling intake/sorting record.

        Arguments:
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``material`` (default ``None``): Optional recyclable material override.

        Returns:
        Dictionary with keys: ``recycling_id``, ``facility_id``, ``material``, ``received_weight_kg``, ``contamination_percent``, ``recovered_weight_kg``, ``residue_weight_kg``, ``revenue``, ``currency``, ``received_at``.

        Example:
        | ${result}= | Generate Recycling Record |
        """
        facility = facility or self.generate_disposal_facility(facility_type="Recycling Center")
        weight = round(random.uniform(50, 15000), 1)
        contamination = round(random.uniform(0, 18), 1)
        recovered = round(weight * (100 - contamination) / 100.0, 1)
        return {
            "recycling_id": f"rcr_{secrets.token_hex(5)}",
            "facility_id": facility.get("facility_id"),
            "material": material or random.choice(["Plastic", "Paper", "Glass", "Metal", "Cardboard", "Electronics", "Textiles"]),
            "received_weight_kg": weight,
            "contamination_percent": contamination,
            "recovered_weight_kg": recovered,
            "residue_weight_kg": round(weight - recovered, 1),
            "revenue": round(recovered * random.uniform(0.2, 1.8), 2),
            "currency": "SAR",
            "received_at": self._iso(self._now() - timedelta(hours=random.randint(1, 48))),
        }

    @keyword("Generate Disposal Facility")
    def generate_disposal_facility(self, name=None, facility_type=None, city=None):
        """Generates a waste disposal/recycling facility.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``facility_type`` (default ``None``): Optional facility type override.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``facility_id``, ``name``, ``facility_type``, ``city``, ``address``, ``daily_capacity_tons``, ``current_throughput_tons``, ``accepted_waste_types``, ``license_expiry``, ``status``.

        Example:
        | ${result}= | Generate Disposal Facility |
        """
        facility_type = facility_type or random.choice(self.FACILITY_TYPES)
        city = city or random.choice(self.CITIES)
        capacity = random.randint(50000, 5000000)
        return {
            "facility_id": f"fac_{secrets.token_hex(4)}",
            "name": name or f"{city} {facility_type}",
            "facility_type": facility_type,
            "city": city,
            "address": f"{random.choice(['Industrial Area', 'Ring Road', 'Highway 40'])} {random.randint(1, 99)}",
            "daily_capacity_tons": capacity,
            "current_throughput_tons": random.randint(0, capacity),
            "accepted_waste_types": random.sample(self.WASTE_TYPES, k=random.randint(2, 5)),
            "license_expiry": (date.today() + timedelta(days=random.randint(-30, 800))).isoformat(),
            "status": random.choice(["operational", "operational", "maintenance", "closed"]),
        }

    @keyword("Generate Waste Complaint")
    def generate_waste_complaint(self, bin=None, category=None, status=None):
        """Generates a citizen waste-service complaint.

        Arguments:
        - ``bin`` (default ``None``): Optional bin value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``complaint_id``, ``reference``, ``category``, ``district``, ``bin_id``, ``reporter_phone``, ``status``, ``created_at``, ``resolved_at``, ``sla_due_at``, ``priority``.

        Example:
        | ${result}= | Generate Waste Complaint |
        """
        bin = bin or self.generate_waste_bin()
        created = self._now() - timedelta(hours=random.randint(1, 120))
        category = category or random.choice(self.COMPLAINT_CATEGORIES)
        return {
            "complaint_id": f"cmp_{secrets.token_hex(5)}",
            "reference": f"WM-{random.randint(100000, 999999)}",
            "category": category,
            "district": bin.get("district"),
            "bin_id": bin.get("bin_id") if category in ("Overflowing Bin", "Damaged Bin") else None,
            "reporter_phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "status": status or random.choice(self.COMPLAINT_STATUSES),
            "created_at": self._iso(created),
            "resolved_at": self._iso(created + timedelta(hours=random.randint(2, 72))) if random.random() < 0.6 else None,
            "sla_due_at": self._iso(created + timedelta(hours=48)),
            "priority": random.choice(["low", "normal", "normal", "high"]),
        }
