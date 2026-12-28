import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MaritimeDataGenerator:
    """
    Robot Framework library for maritime/shipping test data: vessels, voyages,
    port calls, containers, bills of lading, manifests and container events.

    Examples:
    | ${vessel}= | Generate Vessel |
    | ${voyage}= | Generate Voyage | vessel=${vessel} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    VESSEL_TYPES = ["Container Ship", "Bulk Carrier", "Tanker", "Ro-Ro", "General Cargo", "Reefer"]
    FLAGS = ["Saudi Arabia", "PAN", "LR", "MH", "SG", "BS", "MT"]
    PORTS = [
        ("SAJED", "Jeddah", "Saudi Arabia"),
        ("SADMM", "King Abdulaziz Port Dammam", "Saudi Arabia"),
        ("SAJIP", "Jeddah Islamic Port", "Saudi Arabia"),
        ("AEJEA", "Jebel Ali", "UAE"),
        ("EGPSD", "Port Said", "Egypt"),
        ("SGSIN", "Singapore", "Singapore"),
        ("NLRTM", "Rotterdam", "Netherlands"),
        ("CNSHA", "Shanghai", "China"),
    ]
    CONTAINER_TYPES = ["20GP", "40GP", "40HC", "20RF", "40RF", "20OT", "40FR"]
    CARGO_TYPES = ["General", "Reefer", "Hazardous", "Oversized", "Perishable", "Bulk"]
    CONTAINER_EVENTS = ["gate_in", "loaded", "vessel_departed", "transshipment", "vessel_arrived", "discharged", "customs_cleared", "gate_out", "delivered"]
    VOYAGE_STATUSES = ["scheduled", "in_transit", "in_transit", "arrived", "delayed", "completed", "cancelled"]
    SHIPPERS = ["Al Noor Trading", "Gulf Imports", "Saudi Retail Group", "Desert Logistics", "Red Sea Exports", "East Trade Co."]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Vessel Types")
    def get_vessel_types(self):
        """Returns supported vessel types."""
        return list(self.VESSEL_TYPES)

    @keyword("Get Ports")
    def get_ports(self):
        """Returns known ports as dictionaries with code, name and country."""
        return [
            {"code": code, "name": name, "country": country}
            for code, name, country in self.PORTS
        ]

    @keyword("Generate Vessel")
    def generate_vessel(self, name=None, vessel_type=None):
        """Generates a vessel profile."""
        vessel_type = vessel_type or random.choice(self.VESSEL_TYPES)
        if vessel_type not in self.VESSEL_TYPES:
            raise ValueError(f"Unsupported vessel_type '{vessel_type}'")
        imo = f"{random.randint(9000000, 9999999)}"
        return {
            "vessel_id": f"ves_{secrets.token_hex(4)}",
            "name": name or f"{random.choice(['Red Sea', 'Gulf Star', 'Desert Wind', 'Ocean Pioneer', 'Jeddah Express', 'Coral'])} {random.randint(1, 99)}",
            "imo_number": imo,
            "mmsi": f"{random.randint(400000000, 799999999)}",
            "call_sign": f"HZ{secrets.token_hex(2).upper()}",
            "vessel_type": vessel_type,
            "flag": random.choice(self.FLAGS),
            "gross_tonnage": random.randint(5000, 150000),
            "teu_capacity": random.randint(500, 24000) if "Container" in vessel_type else 0,
            "year_built": random.randint(1998, 2025),
            "operator": random.choice(["Bahri", "Maersk", "MSC", "CMA CGM", "Hapag-Lloyd", "Gulf Navigation"]),
            "status": random.choice(["active", "active", "active", "maintenance", "laid_up"]),
        }

    @keyword("Generate Voyage")
    def generate_voyage(self, vessel=None, status=None):
        """Generates a voyage between two ports with ETA/ETD dates."""
        vessel = vessel or self.generate_vessel()
        departure = random.choice(self.PORTS)
        arrival = random.choice([port for port in self.PORTS if port[0] != departure[0]])
        etd = self._now() + timedelta(days=random.randint(-10, 10))
        duration = random.randint(1, 18)
        eta = etd + timedelta(days=duration)
        status = status or random.choice(self.VOYAGE_STATUSES)
        return {
            "voyage_id": f"voy_{secrets.token_hex(4)}",
            "voyage_number": f"{random.randint(100, 999)}{random.choice('EWNS')}",
            "vessel_id": vessel.get("vessel_id"),
            "vessel_name": vessel.get("name"),
            "origin_port": {"code": departure[0], "name": departure[1], "country": departure[2]},
            "destination_port": {"code": arrival[0], "name": arrival[1], "country": arrival[2]},
            "etd": self._iso(etd),
            "eta": self._iso(eta),
            "duration_days": duration,
            "status": status,
            "delay_hours": random.randint(0, 48) if status == "delayed" else 0,
        }

    @keyword("Generate Port Call")
    def generate_port_call(self, voyage=None, port=None):
        """Generates a port call record with arrival/departure and berth details."""
        voyage = voyage or self.generate_voyage()
        if port is None:
            code, name, country = random.choice(self.PORTS)
            port = {"code": code, "name": name, "country": country}
        arrival = self._now() - timedelta(days=random.randint(0, 5))
        stay = random.randint(6, 72)
        return {
            "port_call_id": f"pcl_{secrets.token_hex(4)}",
            "voyage_id": voyage.get("voyage_id"),
            "vessel_id": voyage.get("vessel_id"),
            "port": port,
            "berth": f"{random.choice(['A', 'B', 'C', 'D'])}{random.randint(1, 30)}",
            "arrival_at": self._iso(arrival),
            "departure_at": self._iso(arrival + timedelta(hours=stay)),
            "stay_hours": stay,
            "pilot_onboard": random.choice([True, False]),
            "status": random.choice(["arrived", "berthed", "departed", "delayed"]),
        }

    @keyword("Generate Container")
    def generate_container(self, container_type=None, cargo_type=None):
        """Generates a shipping container record."""
        container_type = container_type or random.choice(self.CONTAINER_TYPES)
        if container_type not in self.CONTAINER_TYPES:
            raise ValueError(f"Unsupported container_type '{container_type}'")
        owner_prefix = random.choice(["MSKU", "MSCU", "CMAU", "HLXU", "TGHU", "TEMU"])
        return {
            "container_id": f"cnr_{secrets.token_hex(4)}",
            "container_number": f"{owner_prefix}{random.randint(1000000, 9999999)}",
            "type": container_type,
            "cargo_type": cargo_type or random.choice(self.CARGO_TYPES),
            "gross_weight_kg": round(random.uniform(2000, 30000), 1),
            "seal_number": f"SL{random.randint(100000, 999999)}",
            "owner": random.choice(["Maersk", "MSC", "CMA CGM", "Bahri", "Triton"]),
            "status": random.choice(["loaded", "in_transit", "discharged", "empty", "customs_hold"]),
        }

    @keyword("Generate Bill Of Lading")
    def generate_bill_of_lading(self, voyage=None, container_count=None):
        """Generates a bill of lading linking a voyage and container list."""
        voyage = voyage or self.generate_voyage()
        count = int(container_count) if container_count is not None else random.randint(1, 5)
        containers = [self.generate_container() for _ in range(count)]
        return {
            "bill_of_lading_id": f"bol_{secrets.token_hex(5)}",
            "bl_number": f"{random.choice(['MAEU', 'MSCU', 'CMDU', 'HLXU'])}{random.randint(100000000, 999999999)}",
            "voyage_id": voyage.get("voyage_id"),
            "shipper": random.choice(self.SHIPPERS),
            "consignee": random.choice(["Al Noor Trading", "Saudi Retail Group", "Riyadh Imports", "Desert Logistics"]),
            "notify_party": random.choice(self.SHIPPERS),
            "origin_port": voyage.get("origin_port"),
            "destination_port": voyage.get("destination_port"),
            "containers": containers,
            "container_count": count,
            "freight_terms": random.choice(["prepaid", "collect"]),
            "issue_date": date.today().isoformat(),
            "status": random.choice(["draft", "issued", "surrendered", "released", "amended"]),
        }

    @keyword("Generate Container Event")
    def generate_container_event(self, container=None, event_type=None, location=None):
        """Generates a container tracking event."""
        container = container or self.generate_container()
        code, name, country = random.choice(self.PORTS)
        event_type = event_type or random.choice(self.CONTAINER_EVENTS)
        return {
            "event_id": f"cev_{secrets.token_hex(4)}",
            "container_id": container.get("container_id"),
            "container_number": container.get("container_number"),
            "event_type": event_type,
            "location": location or {"code": code, "name": name, "country": country},
            "vessel_id": f"ves_{secrets.token_hex(4)}" if event_type in ("loaded", "vessel_departed", "vessel_arrived", "discharged") else None,
            "occurred_at": self._iso(self._now() - timedelta(hours=random.randint(0, 240))),
            "description": f"Container {container.get('container_number')} {event_type.replace('_', ' ')}",
        }
