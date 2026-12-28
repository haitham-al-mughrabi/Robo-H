import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DroneDataGenerator:
    """
    Robot Framework library for drone/UAV test data: drones, pilots, flight
    plans, waypoints, flight logs, batteries and geofence zones.

    Examples:
    | ${drone}= | Generate Drone |
    | ${flight}= | Generate Flight Log | drone=${drone} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    DRONE_MODELS = ["DJI Matrice 350", "DJI Mavic 3 Enterprise", "Autel EVO II", "Wing WingtraOne", "Skydio X10", "Parrot Anafi"]
    DRONE_TYPES = ["Survey", "Delivery", "Inspection", "Agriculture", "Search and Rescue", "Cinematography"]
    STATUSES = ["active", "active", "active", "charging", "maintenance", "retired", "lost"]
    FLIGHT_MODES = ["manual", "autonomous", "waypoint", "return_to_home", "follow_me"]
    FLIGHT_STATUSES = ["planned", "in_flight", "completed", "completed", "aborted", "failed"]
    BATTERY_STATUSES = ["healthy", "healthy", "healthy", "degraded", "faulty", "charging"]
    ZONE_TYPES = ["No-Fly Zone", "Restricted", "Airport Buffer", "Military", "Privacy Zone", "Temporary"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "AlUla", "NEOM", "Abha"]
    PURPOSE = ["Aerial survey", "Site inspection", "Delivery test", "Crop monitoring", "Event coverage", "Search operation"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Drone Models")
    def get_drone_models(self):
        """Returns sample drone models.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Drone Models |
        """
        return list(self.DRONE_MODELS)

    @keyword("Get Flight Modes")
    def get_flight_modes(self):
        """Returns supported flight modes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Flight Modes |
        """
        return list(self.FLIGHT_MODES)

    @keyword("Generate Drone")
    def generate_drone(self, model=None, drone_type=None, status=None):
        """Generates a drone/UAV asset record.

        Arguments:
        - ``model`` (default ``None``): Optional model override.
        - ``drone_type`` (default ``None``): Optional drone type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``drone_id``, ``registration``, ``model``, ``drone_type``, ``serial_number``, ``operator``, ``firmware``, ``max_flight_minutes``, ``max_payload_kg``, ``max_speed_ms``, ``status``, ``last_maintenance_date``, ``total_flight_hours``.

        Example:
        | ${result}= | Generate Drone |
        """
        model = model or random.choice(self.DRONE_MODELS)
        drone_type = drone_type or random.choice(self.DRONE_TYPES)
        if drone_type not in self.DRONE_TYPES:
            raise ValueError(f"Unsupported drone_type '{drone_type}'")
        return {
            "drone_id": f"drn_{secrets.token_hex(5)}",
            "registration": f"DRN-{random.randint(10000, 99999)}",
            "model": model,
            "drone_type": drone_type,
            "serial_number": f"SN{secrets.token_hex(5).upper()}",
            "operator": random.choice(["Saudi Drone Services", "Gulf Aerial Surveys", "Desert Wings", "SkyEye", "Riyadh Logistics"]),
            "firmware": f"{random.randint(1, 5)}.{random.randint(0, 9)}.{random.randint(0, 9)}",
            "max_flight_minutes": random.choice([20, 25, 35, 45, 55, 75]),
            "max_payload_kg": round(random.uniform(0.5, 15), 2),
            "max_speed_ms": random.randint(10, 30),
            "status": status or random.choice(self.STATUSES),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "total_flight_hours": round(random.uniform(0, 800), 1),
        }

    @keyword("Generate Drone Pilot")
    def generate_drone_pilot(self, name=None, city=None):
        """Generates a licensed drone pilot profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``pilot_id``, ``license_number``, ``name``, ``license_class``, ``license_expiry``, ``city``, ``email``, ``phone``, ``flight_hours``, ``status``.

        Example:
        | ${result}= | Generate Drone Pilot |
        """
        return {
            "pilot_id": f"plt_{secrets.token_hex(4)}",
            "license_number": f"UAV-{random.randint(100000, 999999)}",
            "name": name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "license_class": random.choice(["A1/A3", "A2", "Commercial", "Instructor"]),
            "license_expiry": (date.today() + timedelta(days=random.randint(-30, 900))).isoformat(),
            "city": city or random.choice(self.CITIES),
            "email": f"pilot_{secrets.token_hex(3)}@example.com",
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "flight_hours": round(random.uniform(0, 2000), 1),
            "status": random.choice(["active", "active", "active", "suspended", "expired"]),
        }

    @keyword("Generate Flight Plan")
    def generate_flight_plan(self, drone=None, pilot=None, waypoint_count=None):
        """Generates a flight plan with waypoints and geofence status.

        Arguments:
        - ``drone`` (default ``None``): Optional drone value; the default or a generated value is used when omitted.
        - ``pilot`` (default ``None``): Optional pilot value; the default or a generated value is used when omitted.
        - ``waypoint_count`` (default ``None``): Optional number of waypoint items; randomized when omitted.

        Returns:
        Dictionary with keys: ``flight_plan_id``, ``drone_id``, ``pilot_id``, ``name``, ``purpose``, ``city``, ``waypoints``, ``waypoint_count``, ``flight_mode``, ``planned_start``, ``estimated_duration_minutes``, ``max_altitude_m``, ``geofence_checked``, ``status``.

        Example:
        | ${result}= | Generate Flight Plan |
        """
        drone = drone or self.generate_drone()
        pilot = pilot or self.generate_drone_pilot()
        count = int(waypoint_count) if waypoint_count is not None else random.randint(2, 10)
        city = random.choice(self.CITIES)
        waypoints = []
        for index in range(count):
            waypoints.append(
                {
                    "sequence": index + 1,
                    "lat": round(random.uniform(24.5, 25.0), 5),
                    "lon": round(random.uniform(46.5, 47.0), 5),
                    "altitude_m": random.randint(30, 400),
                    "action": random.choice(["takeoff", "fly", "hover", "capture", "drop", "land"]),
                    "speed_ms": random.randint(3, 18),
                }
            )
        return {
            "flight_plan_id": f"flp_{secrets.token_hex(5)}",
            "drone_id": drone.get("drone_id"),
            "pilot_id": pilot.get("pilot_id"),
            "name": f"{city} {random.choice(self.PURPOSE)} {random.randint(1, 99)}",
            "purpose": random.choice(self.PURPOSE),
            "city": city,
            "waypoints": waypoints,
            "waypoint_count": count,
            "flight_mode": random.choice(self.FLIGHT_MODES),
            "planned_start": self._iso(self._now() + timedelta(hours=random.randint(1, 72))),
            "estimated_duration_minutes": count * random.randint(2, 6),
            "max_altitude_m": random.randint(50, 400),
            "geofence_checked": random.choice([True, True, False]),
            "status": random.choice(["draft", "approved", "approved", "rejected", "expired"]),
        }

    @keyword("Generate Flight Log")
    def generate_flight_log(self, drone=None, pilot=None, flight_plan=None, status=None):
        """Generates a completed/attempted flight log with telemetry summary.

        Arguments:
        - ``drone`` (default ``None``): Optional drone value; the default or a generated value is used when omitted.
        - ``pilot`` (default ``None``): Optional pilot value; the default or a generated value is used when omitted.
        - ``flight_plan`` (default ``None``): Optional flight plan value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``flight_log_id``, ``drone_id``, ``pilot_id``, ``flight_plan_id``, ``started_at``, ``ended_at``, ``duration_minutes``, ``distance_km``, ``max_altitude_m``, ``max_speed_ms``, ``battery_start_percent``, ``battery_end_percent``, ``flight_mode``, ``status``, ``signal_lost_events``, ``payload_dropped``, ``notes``.

        Example:
        | ${result}= | Generate Flight Log |
        """
        drone = drone or self.generate_drone()
        pilot = pilot or self.generate_drone_pilot()
        flight_plan = flight_plan or self.generate_flight_plan(drone, pilot)
        started = self._now() - timedelta(hours=random.randint(1, 72))
        duration = random.randint(5, int(drone.get("max_flight_minutes", 30)))
        ended = started + timedelta(minutes=duration)
        distance_km = round(duration * random.uniform(0.15, 0.55), 2)
        return {
            "flight_log_id": f"flg_{secrets.token_hex(5)}",
            "drone_id": drone.get("drone_id"),
            "pilot_id": pilot.get("pilot_id"),
            "flight_plan_id": flight_plan.get("flight_plan_id"),
            "started_at": self._iso(started),
            "ended_at": self._iso(ended),
            "duration_minutes": duration,
            "distance_km": distance_km,
            "max_altitude_m": random.randint(30, 400),
            "max_speed_ms": random.randint(5, 25),
            "battery_start_percent": random.randint(70, 100),
            "battery_end_percent": random.randint(5, 50),
            "flight_mode": flight_plan.get("flight_mode", "autonomous"),
            "status": status or random.choice(self.FLIGHT_STATUSES),
            "signal_lost_events": random.randint(0, 3),
            "payload_dropped": random.choice([True, False]) if drone.get("drone_type") == "Delivery" else False,
            "notes": random.choice(["", "Normal flight", "Windy conditions", "Returned to home automatically", "Avoided restricted area"]),
        }

    @keyword("Generate Drone Battery")
    def generate_drone_battery(self, drone=None, status=None):
        """Generates a drone battery health record.

        Arguments:
        - ``drone`` (default ``None``): Optional drone value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``battery_id``, ``serial_number``, ``drone_model``, ``capacity_mah``, ``cell_count``, ``cycle_count``, ``health_percent``, ``voltage_full``, ``status``, ``last_charged_at``, ``storage_percent``.

        Example:
        | ${result}= | Generate Drone Battery |
        """
        drone = drone or self.generate_drone()
        cycles = random.randint(5, 400)
        capacity = random.choice([4000, 5000, 6000, 8000, 10000])
        health = max(50.0, round(100 - cycles * random.uniform(0.05, 0.15), 1))
        return {
            "battery_id": f"bat_{secrets.token_hex(4)}",
            "serial_number": f"BAT-{secrets.token_hex(4).upper()}",
            "drone_model": drone.get("model"),
            "capacity_mah": capacity,
            "cell_count": random.choice([3, 4, 6, 12]),
            "cycle_count": cycles,
            "health_percent": health,
            "voltage_full": round(random.uniform(11.1, 52.0), 1),
            "status": status or random.choice(self.BATTERY_STATUSES),
            "last_charged_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
            "storage_percent": random.randint(30, 80),
        }

    @keyword("Generate Geofence Zone")
    def generate_geofence_zone(self, name=None, zone_type=None, city=None):
        """Generates a geofence/airspace restriction zone.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``zone_type`` (default ``None``): Optional zone type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``zone_id``, ``name``, ``zone_type``, ``city``, ``radius_m``, ``center``, ``max_altitude_m``, ``active_from``, ``active_until``, ``authority``, ``status``, ``lat``, ``lon``.

        Example:
        | ${result}= | Generate Geofence Zone |
        """
        zone_type = zone_type or random.choice(self.ZONE_TYPES)
        city = city or random.choice(self.CITIES)
        center_lat = round(random.uniform(24.5, 25.0), 5)
        center_lon = round(random.uniform(46.5, 47.0), 5)
        return {
            "zone_id": f"geo_{secrets.token_hex(4)}",
            "name": name or f"{city} {zone_type} {random.randint(1, 99)}",
            "zone_type": zone_type,
            "city": city,
            "radius_m": random.randint(200, 15000),
            "center": {"lat": center_lat, "lon": center_lon},
            "max_altitude_m": random.choice([0, 60, 120, 300]),
            "active_from": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "active_until": (date.today() + timedelta(days=random.randint(1, 365))).isoformat(),
            "authority": random.choice(["GACA", "Military", "Municipality", "Airport Authority", "NEOM"]),
            "status": random.choice(["active", "active", "active", "expired", "planned"]),
        }
