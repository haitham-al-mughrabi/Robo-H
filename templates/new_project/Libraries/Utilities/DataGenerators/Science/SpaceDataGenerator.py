import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SpaceDataGenerator:
    """
    Robot Framework library for space/aerospace test data: missions, satellites,
    launches, orbits, ground-station passes and payload products.

    Examples:
    | ${mission}= | Generate Space Mission |
    | ${satellite}= | Generate Satellite | mission=${mission} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MISSION_TYPES = ["Earth Observation", "Communication", "Navigation", "Scientific", "Technology Demo", "Crewed", "Lunar", "Deep Space"]
    AGENCIES = ["Saudi Space Agency", "NASA", "ESA", "ISRO", "JAXA", "CNSA", "SpaceX"]
    LAUNCH_VEHICLES = ["Falcon 9", "Ariane 6", "Electron", "Vega-C", "Long March 5", "PSLV", "Starship"]
    LAUNCH_SITES = ["Kennedy Space Center", "Guiana Space Centre", "Mahia LC-1", "Tanegashima", "Wenchang", "Sriharikota"]
    ORBIT_CLASSES = ["LEO", "MEO", "GEO", "SSO", "HEO", "Lunar Transfer", "Interplanetary"]
    SATELLITE_STATUSES = ["in_development", "pre_launch", "commissioning", "operational", "operational", "decommissioned", "lost"]
    PAYLOAD_TYPES = ["Optical Camera", "SAR Radar", "Transponder", "AIS Receiver", "IoT Payload", "Spectrometer", "Navigation Payload"]
    STATUSES = ["planned", "scheduled", "launched", "in_orbit", "completed", "failed", "scrubbed"]
    COUNTRIES = ["Saudi Arabia", "USA", "France", "Japan", "India", "China", "UAE", "UK"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Mission Types")
    def get_mission_types(self):
        """Returns supported space mission types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Mission Types |
        """
        return list(self.MISSION_TYPES)

    @keyword("Get Orbit Classes")
    def get_orbit_classes(self):
        """Returns supported orbit classes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Orbit Classes |
        """
        return list(self.ORBIT_CLASSES)

    @keyword("Generate Space Mission")
    def generate_space_mission(self, name=None, mission_type=None, agency=None, status=None):
        """Generates a space mission profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``mission_type`` (default ``None``): Optional mission type override; a realistic value is chosen when omitted.
        - ``agency`` (default ``None``): Optional agency value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``mission_id``, ``name``, ``mission_type``, ``lead_agency``, ``partner_agencies``, ``status``, ``start_date``, ``launch_date``, ``objective``, ``budget_musd``, ``currency``.

        Example:
        | ${result}= | Generate Space Mission |
        """
        mission_type = mission_type or random.choice(self.MISSION_TYPES)
        if mission_type not in self.MISSION_TYPES:
            raise ValueError(f"Unsupported mission_type '{mission_type}'")
        start = date.today() - timedelta(days=random.randint(0, 1200))
        return {
            "mission_id": f"msn_{secrets.token_hex(4)}",
            "name": name or f"Mission {random.choice(['Noor', 'Falak', 'Saudisat', 'Desert Star', 'Horizon', 'Atlas'])} {random.randint(1, 99)}",
            "mission_type": mission_type,
            "lead_agency": agency or random.choice(self.AGENCIES),
            "partner_agencies": random.sample([a for a in self.AGENCIES if a != (agency or "")], k=min(len([a for a in self.AGENCIES if a != (agency or "")]), random.randint(0, 2))),
            "status": status or random.choice(self.STATUSES),
            "start_date": start.isoformat(),
            "launch_date": (start + timedelta(days=random.randint(30, 500))).isoformat() if random.random() < 0.7 else None,
            "objective": f"{mission_type} mission to support national capabilities.",
            "budget_musd": round(random.uniform(5, 1500), 2),
            "currency": "USD",
        }

    @keyword("Generate Satellite")
    def generate_satellite(self, mission=None, orbit_class=None, status=None):
        """Generates a satellite record with mass, power and payload.

        Arguments:
        - ``mission`` (default ``None``): Optional mission value; the default or a generated value is used when omitted.
        - ``orbit_class`` (default ``None``): Optional orbit class value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``satellite_id``, ``name``, ``mission_id``, ``mission_type``, ``orbit_class``, ``payload_type``, ``mass_kg``, ``power_watts``, ``design_life_years``, ``status``, ``launch_date``, ``operator``, ``norad_id``.

        Example:
        | ${result}= | Generate Satellite |
        """
        mission = mission or self.generate_space_mission()
        orbit_class = orbit_class or random.choice(self.ORBIT_CLASSES)
        if orbit_class not in self.ORBIT_CLASSES:
            raise ValueError(f"Unsupported orbit_class '{orbit_class}'")
        return {
            "satellite_id": f"sat_{secrets.token_hex(4)}",
            "name": f"{mission.get('name', 'Sat')}-{random.choice(['A', 'B', 'C', '1', '2'])}",
            "mission_id": mission.get("mission_id"),
            "mission_type": mission.get("mission_type"),
            "orbit_class": orbit_class,
            "payload_type": random.choice(self.PAYLOAD_TYPES),
            "mass_kg": round(random.uniform(2, 6500), 1),
            "power_watts": random.randint(10, 12000),
            "design_life_years": random.choice([1, 2, 3, 5, 7, 10, 15]),
            "status": status or random.choice(self.SATELLITE_STATUSES),
            "launch_date": mission.get("launch_date"),
            "operator": mission.get("lead_agency", random.choice(self.AGENCIES)),
            "norad_id": random.randint(10000, 99999) if mission.get("launch_date") else None,
        }

    @keyword("Generate Launch Event")
    def generate_launch_event(self, mission=None, satellite=None, status=None):
        """Generates a launch event with vehicle, site and window.

        Arguments:
        - ``mission`` (default ``None``): Optional mission value; the default or a generated value is used when omitted.
        - ``satellite`` (default ``None``): Optional satellite value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``launch_id``, ``mission_id``, ``satellite_id``, ``launch_vehicle``, ``launch_site``, ``launch_provider``, ``scheduled_at``, ``actual_at``, ``window_minutes``, ``pad``, ``status``, ``outcome``, ``payload_mass_kg``.

        Example:
        | ${result}= | Generate Launch Event |
        """
        mission = mission or self.generate_space_mission()
        satellite = satellite or self.generate_satellite(mission=mission)
        launch_time = self._now() + timedelta(days=random.randint(-60, 90), hours=random.randint(0, 12))
        status = status or random.choice(self.STATUSES)
        return {
            "launch_id": f"lnc_{secrets.token_hex(4)}",
            "mission_id": mission.get("mission_id"),
            "satellite_id": satellite.get("satellite_id"),
            "launch_vehicle": random.choice(self.LAUNCH_VEHICLES),
            "launch_site": random.choice(self.LAUNCH_SITES),
            "launch_provider": random.choice(self.AGENCIES + ["SpaceX", "Arianespace", "Rocket Lab", "ISRO"]),
            "scheduled_at": self._iso(launch_time),
            "actual_at": self._iso(launch_time + timedelta(minutes=random.randint(0, 45))) if status in ("launched", "in_orbit", "completed") else None,
            "window_minutes": random.choice([10, 30, 60, 120]),
            "pad": f"LC-{random.randint(1, 40)}{random.choice(['A', 'B', ''])}".strip(),
            "status": status,
            "outcome": random.choice(["success", "success", "success", "failure", "partial"]) if status in ("launched", "in_orbit", "completed", "failed") else None,
            "payload_mass_kg": satellite.get("mass_kg"),
        }

    @keyword("Generate Orbit")
    def generate_orbit(self, satellite=None, orbit_class=None):
        """Generates orbital parameters for a satellite.

        Arguments:
        - ``satellite`` (default ``None``): Optional satellite value; the default or a generated value is used when omitted.
        - ``orbit_class`` (default ``None``): Optional orbit class value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``orbit_id``, ``satellite_id``, ``orbit_class``, ``altitude_km``, ``inclination_deg``, ``eccentricity``, ``period_minutes``, ``raan_deg``, ``argument_of_perigee_deg``, ``epoch``.

        Example:
        | ${result}= | Generate Orbit |
        """
        satellite = satellite or self.generate_satellite()
        orbit_class = orbit_class or satellite.get("orbit_class", random.choice(self.ORBIT_CLASSES))
        altitude_ranges = {
            "LEO": (400, 1200), "SSO": (500, 900), "MEO": (2000, 20000),
            "GEO": (35786, 35786), "HEO": (500, 40000), "Lunar Transfer": (100000, 400000), "Interplanetary": (500000, 50000000),
        }
        low, high = altitude_ranges.get(orbit_class, (400, 1200))
        altitude = random.randint(low, high)
        period = round(90 + altitude / 300.0, 1) if orbit_class in ("LEO", "SSO") else round(random.uniform(180, 1440), 1)
        return {
            "orbit_id": f"orb_{secrets.token_hex(4)}",
            "satellite_id": satellite.get("satellite_id"),
            "orbit_class": orbit_class,
            "altitude_km": altitude,
            "inclination_deg": round(random.uniform(0, 98), 2),
            "eccentricity": round(random.uniform(0.0001, 0.05), 5),
            "period_minutes": period,
            "raan_deg": round(random.uniform(0, 360), 2),
            "argument_of_perigee_deg": round(random.uniform(0, 360), 2),
            "epoch": self._iso(self._now()),
        }

    @keyword("Generate Ground Station Pass")
    def generate_ground_station_pass(self, satellite=None, station=None):
        """Generates a ground-station contact/pass record.

        Arguments:
        - ``satellite`` (default ``None``): Optional satellite value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``pass_id``, ``satellite_id``, ``satellite_name``, ``station``, ``aos``, ``los``, ``duration_seconds``, ``max_elevation_deg``, ``azimuth_start_deg``, ``azimuth_end_deg``, ``data_volume_mb``, ``link_status``.

        Example:
        | ${result}= | Generate Ground Station Pass |
        """
        satellite = satellite or self.generate_satellite()
        station = station or random.choice(["Riyadh Ground Station", "Jeddah Ground Station", "AlUla Ground Station", "Svalbard Station", "Punta Arenas Station"])
        aos = self._now() + timedelta(minutes=random.randint(5, 600))
        duration = random.randint(120, 900)
        return {
            "pass_id": f"pass_{secrets.token_hex(4)}",
            "satellite_id": satellite.get("satellite_id"),
            "satellite_name": satellite.get("name"),
            "station": station,
            "aos": self._iso(aos),
            "los": self._iso(aos + timedelta(seconds=duration)),
            "duration_seconds": duration,
            "max_elevation_deg": round(random.uniform(5, 89), 1),
            "azimuth_start_deg": round(random.uniform(0, 360), 1),
            "azimuth_end_deg": round(random.uniform(0, 360), 1),
            "data_volume_mb": random.randint(10, 50000),
            "link_status": random.choice(["scheduled", "completed", "completed", "missed", "failed"]),
        }

    @keyword("Generate Payload Product")
    def generate_payload_product(self, satellite=None, product_type=None):
        """Generates an Earth-observation/data product record.

        Arguments:
        - ``satellite`` (default ``None``): Optional satellite value; the default or a generated value is used when omitted.
        - ``product_type`` (default ``None``): Optional product type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``product_id``, ``satellite_id``, ``product_type``, ``acquired_at``, ``cloud_cover_percent``, ``resolution_m``, ``bounding_box``, ``size_mb``, ``license``, ``url``, ``status``, ``north``, ``south``, ``east``, ``west``.

        Example:
        | ${result}= | Generate Payload Product |
        """
        satellite = satellite or self.generate_satellite()
        return {
            "product_id": f"prd_{secrets.token_hex(5)}",
            "satellite_id": satellite.get("satellite_id"),
            "product_type": product_type or random.choice(["GeoTIFF", "Raw Frame", "Level-2A", "SAR Image", "Spectrum", "Telemetry Dump"]),
            "acquired_at": self._iso(self._now() - timedelta(hours=random.randint(1, 240))),
            "cloud_cover_percent": round(random.uniform(0, 100), 1),
            "resolution_m": random.choice([0.5, 1, 3, 10, 30, 250]),
            "bounding_box": {
                "north": round(random.uniform(24, 32), 4), "south": round(random.uniform(16, 24), 4),
                "east": round(random.uniform(45, 56), 4), "west": round(random.uniform(35, 45), 4),
            },
            "size_mb": round(random.uniform(5, 5000), 1),
            "license": random.choice(["open", "commercial", "government", "restricted"]),
            "url": f"https://archive.example.com/products/{secrets.token_hex(4)}.tif",
            "status": random.choice(["available", "available", "processing", "archived", "failed"]),
        }
