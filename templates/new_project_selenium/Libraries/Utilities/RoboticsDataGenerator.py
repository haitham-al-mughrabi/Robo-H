import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class RoboticsDataGenerator:
    """
    Robot Framework library for robotics/automation test data: robots, tasks,
    fleet deployments, sensor calibrations, maintenance orders, safety
    incidents, software deployments and energy reports.

    Examples:
    | ${robot}= | Generate Robot | robot_type="Cobot" |
    | ${task}= | Generate Robotics Task | robot=${robot} |
    | ${deployment}= | Generate Fleet Deployment | robots_count=12 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ROBOT_TYPES = ["Industrial Arm", "Cobot", "AMR", "AGV", "Humanoid", "Service Robot", "Cleaning Robot", "Warehouse Robot", "Inspection Robot", "Drone", "Surgical Robot", "Educational"]
    MANUFACTURERS = ["ABB", "KUKA", "Fanuc", "Universal Robots", "Yaskawa", "Boston Dynamics", "MiR", "Fetch Robotics", "DJI", "Techman", "Doosan", "Local Robotics"]
    SENSORS = ["2D LiDAR", "3D LiDAR", "RGB Camera", "Depth Camera", "IMU", "Force/Torque Sensor", "Ultrasonic", "Infrared", "Barcode Scanner", "GPS", "Wheel Encoder", "Microphone", "Temperature Sensor"]
    TASK_TYPES = ["Pick and Place", "Palletizing", "Welding", "Assembly", "Inspection", "Delivery", "Patrol", "Cleaning", "Sorting", "Machine Tending", "Quality Scan", "Mapping"]
    TASK_STATUSES = ["queued", "assigned", "in_progress", "in_progress", "paused", "completed", "completed", "failed", "cancelled"]
    MAINTENANCE_TYPES = ["Preventive Maintenance", "Corrective Repair", "Firmware Update", "Battery Replacement", "Sensor Replacement", "Joint Calibration", "Software Update", "Full Overhaul"]
    INCIDENT_TYPES = ["Collision", "Emergency Stop", "Overheating", "Battery Fire Risk", "Payload Drop", "Unexpected Movement", "Path Deviation", "Sensor Failure", "Human Proximity"]
    SITES = ["Riyadh Logistics Hub", "Dammam Port", "Jeddah Distribution Center", "NEOM Construction Site", "Riyadh Manufacturing Plant", "KAEC Warehouse", "Saudi Hospital Automation", "AlUla Tourism Operations"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "AlUla", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(RoboticsDataGenerator.FIRST_NAMES)} {random.choice(RoboticsDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _robot_id():
        return f"rbt_{secrets.token_hex(4)}"

    @keyword("Get Robot Types")
    def get_robot_types(self):
        """Returns supported robot types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Robot Types |
        """
        return list(self.ROBOT_TYPES)

    @keyword("Get Sensor Types")
    def get_sensor_types(self):
        """Returns supported robot sensor types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Sensor Types |
        """
        return list(self.SENSORS)

    @keyword("Generate Robot")
    def generate_robot(self, name=None, robot_type=None, manufacturer=None, model=None, site=None, status=None):
        """Generates a robot asset with type, payload, sensors, firmware, location and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``robot_type`` (default ``None``): Optional robot type override; a realistic value is chosen when omitted.
        - ``manufacturer`` (default ``None``): Optional manufacturer value; the default or a generated value is used when omitted.
        - ``model`` (default ``None``): Optional model override.
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``robot_id``, ``robot_code``, ``name``, ``serial_number``, ``robot_type``, ``manufacturer``, ``model``, ``payload_kg``, ``reach_mm``, ``axes``, ``max_speed_ms``, ``repeatability_mm``, ``weight_kg``, ``sensors``, ``camera_count``, ``battery_capacity_wh``, ``battery_percent``, ``charging_time_minutes``, ``runtime_hours``, ``power_source``, ``operating_voltage_v``, ``firmware_version``, ``software_version``, ``os``, ``ip_address``, ``site``, ``zone``, ``purchase_date``, ``warranty_expiry``, ``hourly_operating_cost``, ``total_operating_hours``, ``maintenance_interval_hours``, ``last_maintenance_date``, ``next_maintenance_date``, ``safety_rating``, ``collaborative``, ``status``.

        Example:
        | ${result}= | Generate Robot |
        """
        robot_type = robot_type or random.choice(self.ROBOT_TYPES)
        if robot_type not in self.ROBOT_TYPES:
            raise ValueError(f"Unsupported robot_type '{robot_type}'")
        manufacturer = manufacturer or random.choice(self.MANUFACTURERS)
        model = model or f"{manufacturer[:3].upper()}-{random.choice(['Pro', 'S', 'X', 'M', 'L', 'C', 'AMR'])}{random.randint(100, 999)}"
        purchased = date.today() - timedelta(days=random.randint(30, 2200))
        battery = round(random.uniform(20, 100), 1) if robot_type not in ("Industrial Arm",) else None
        return {
            "robot_id": self._robot_id(),
            "robot_code": f"RBT-{random.randint(1000, 9999)}",
            "name": name or f"{robot_type} {random.choice(['Alpha', 'Bravo', 'Titan', 'Atlas', 'Nova', 'Orion', 'Echo', 'Vector'])} {random.randint(1, 99)}",
            "serial_number": f"SN-{secrets.token_hex(6).upper()}",
            "robot_type": robot_type,
            "manufacturer": manufacturer,
            "model": model,
            "payload_kg": round(random.uniform(0.5, 2500), 1) if robot_type != "Drone" else round(random.uniform(0.2, 25), 1),
            "reach_mm": random.randint(300, 3500) if robot_type not in ("AMR", "AGV", "Drone", "Cleaning Robot") else None,
            "axes": random.choice([4, 6, 6, 7]) if robot_type in ("Industrial Arm", "Cobot", "Surgical Robot") else None,
            "max_speed_ms": round(random.uniform(0.2, 2.5), 2) if robot_type in ("AMR", "AGV", "Drone", "Warehouse Robot", "Humanoid") else None,
            "repeatability_mm": round(random.uniform(0.02, 1.5), 2),
            "weight_kg": round(random.uniform(8, 1800), 1),
            "sensors": random.sample(self.SENSORS, k=random.randint(2, 6)),
            "camera_count": random.randint(0, 6),
            "battery_capacity_wh": random.choice([240, 360, 480, 720, 1000, 1500]) if battery is not None else 0,
            "battery_percent": battery,
            "charging_time_minutes": random.randint(30, 240) if battery is not None else 0,
            "runtime_hours": round(random.uniform(2, 12), 1) if battery is not None else None,
            "power_source": "Battery" if battery is not None else random.choice(["AC Mains", "Compressed Air", "Hydraulic", "Direct Power"]),
            "operating_voltage_v": random.choice([24, 48, 110, 230, 400]),
            "firmware_version": f"{random.randint(1, 5)}.{random.randint(0, 9)}.{random.randint(0, 9)}",
            "software_version": f"{random.randint(1, 4)}.{random.randint(0, 9)}",
            "os": random.choice(["ROS 2 Humble", "ROS 2 Jazzy", "Proprietary", "Ubuntu 22.04", "Windows 11 IoT", "RTOS"]),
            "ip_address": f"10.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(2, 254)}",
            "site": site or random.choice(self.SITES),
            "zone": random.choice(["Zone A", "Zone B", "Warehouse Floor", "Assembly Line 1", "Assembly Line 2", "Perimeter", "Loading Dock", "Clean Room"]),
            "purchase_date": purchased.isoformat(),
            "warranty_expiry": (purchased + timedelta(days=random.choice([365, 730, 1095]))).isoformat(),
            "hourly_operating_cost": round(random.uniform(5, 120), 2),
            "total_operating_hours": random.randint(10, 25000),
            "maintenance_interval_hours": random.choice([500, 1000, 2000, 4000]),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "next_maintenance_date": (date.today() + timedelta(days=random.randint(1, 90))).isoformat(),
            "safety_rating": random.choice(["ISO 10218", "ISO/TS 15066", "ISO 3691-4", "IEC 61508", "CE", "SASO"]),
            "collaborative": robot_type == "Cobot",
            "status": status or random.choice(["active", "active", "active", "idle", "charging", "maintenance", "fault", "offline", "retired"]),
        }

    @keyword("Generate Robotics Task")
    def generate_robotics_task(self, robot=None, task_type=None, priority=None, status=None):
        """Generates a robot task with type, location, timing, progress, items and errors.

        Arguments:
        - ``robot`` (default ``None``): Optional robot value; the default or a generated value is used when omitted.
        - ``task_type`` (default ``None``): Optional task type override; a realistic value is chosen when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``task_id``, ``task_code``, ``robot_id``, ``robot_code``, ``robot_name``, ``robot_type``, ``site``, ``zone``, ``task_type``, ``priority``, ``description``, ``status``, ``progress_percent``, ``created_at``, ``started_at``, ``completed_at``, ``duration_minutes``, ``items_planned``, ``items_processed``, ``items_failed``, ``cycle_time_seconds``, ``path_length_m``, ``battery_used_percent``, ``speed_mode``, ``operator``, ``error_code``, ``retry_count``, ``notes``.

        Example:
        | ${result}= | Generate Robotics Task |
        """
        robot = robot or self.generate_robot()
        if task_type or random.random() < 0.7:
            task_type = task_type or random.choice(self.TASK_TYPES)
        if task_type not in self.TASK_TYPES:
            task_type = random.choice(self.TASK_TYPES)
        priority = priority or random.choice(["low", "normal", "normal", "high", "urgent"])
        status = status or random.choice(self.TASK_STATUSES)
        created = self._now() - timedelta(minutes=random.randint(1, 720))
        started = created + timedelta(seconds=random.randint(10, 600)) if status != "queued" else None
        duration = random.randint(1, 240)
        completed = started + timedelta(minutes=duration) if started and status in ("completed", "failed") else None
        items_planned = random.randint(1, 500)
        progress = 100 if status == "completed" else (0 if status == "queued" else random.randint(1, 99))
        return {
            "task_id": f"rtk_{secrets.token_hex(4)}",
            "task_code": f"TASK-{random.randint(100000, 999999)}",
            "robot_id": robot.get("robot_id"),
            "robot_code": robot.get("robot_code"),
            "robot_name": robot.get("name"),
            "robot_type": robot.get("robot_type"),
            "site": robot.get("site"),
            "zone": robot.get("zone"),
            "task_type": task_type,
            "priority": priority,
            "description": f"{task_type} operation assigned to {robot.get('name')}",
            "status": status,
            "progress_percent": progress,
            "created_at": self._iso(created),
            "started_at": self._iso(started) if started else None,
            "completed_at": self._iso(completed) if completed else None,
            "duration_minutes": duration if started else None,
            "items_planned": items_planned,
            "items_processed": int(items_planned * progress / 100.0),
            "items_failed": random.randint(0, max(1, int(items_planned * 0.05))) if status in ("completed", "failed", "in_progress") else 0,
            "cycle_time_seconds": round(random.uniform(5, 180), 1),
            "path_length_m": round(random.uniform(5, 2500), 1),
            "battery_used_percent": random.randint(0, 60) if robot.get("battery_capacity_wh") else 0,
            "speed_mode": random.choice(["slow", "normal", "fast", "adaptive"]),
            "operator": self._person(),
            "error_code": random.choice(["E-STOP", "OBSTACLE_DETECTED", "PATH_BLOCKED", "LOW_BATTERY", "GRIPPER_TIMEOUT", "VISION_ERROR"]) if status == "failed" else None,
            "retry_count": random.randint(0, 3) if status in ("failed", "completed") else 0,
            "notes": random.choice(["", "Priority order", "Supervisor approval required", "Reduced speed in human zone", "Battery swap after task"]),
        }

    @keyword("Generate Fleet Deployment")
    def generate_fleet_deployment(self, site=None, robots_count=None, city=None, status=None):
        """Generates a robot fleet deployment with robots, zones, metrics and incidents.

        Arguments:
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``robots_count`` (default ``None``): Optional number of robots items; randomized when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``deployment_id``, ``deployment_code``, ``name``, ``site``, ``city``, ``robots_count``, ``active_robots``, ``robots``, ``fleet_manager``, ``supervisor``, ``deployed_date``, ``operating_hours_per_day``, ``uptime_percent``, ``tasks_completed_total``, ``tasks_completed_today``, ``throughput_per_hour``, ``avg_battery_swap_minutes``, ``zone_map``, ``charging_stations``, ``incidents_last_30_days``, ``safety_zones_configured``, ``fleet_management_software``, ``api_integration``, ``currency``, ``monthly_operating_cost``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Fleet Deployment |
        """
        site = site or random.choice(self.SITES)
        city = city or random.choice(self.CITIES)
        count = int(robots_count) if robots_count is not None else random.randint(1, 60)
        robots = []
        for _ in range(count):
            robot = self.generate_robot(site=site, status="active" if random.random() < 0.8 else random.choice(["idle", "charging", "maintenance"]))
            robots.append({"robot_id": robot["robot_id"], "robot_code": robot["robot_code"], "name": robot["name"], "robot_type": robot["robot_type"], "status": robot["status"], "battery_percent": robot["battery_percent"]})
        active = sum(1 for r in robots if r["status"] == "active")
        deployed = date.today() - timedelta(days=random.randint(1, 500))
        return {
            "deployment_id": f"rfd_{secrets.token_hex(4)}",
            "deployment_code": f"FLT-{random.randint(1000, 9999)}",
            "name": f"{site} Fleet Deployment",
            "site": site,
            "city": city,
            "robots_count": count,
            "active_robots": active,
            "robots": robots,
            "fleet_manager": self._person(),
            "supervisor": self._person(),
            "deployed_date": deployed.isoformat(),
            "operating_hours_per_day": random.choice([8, 12, 16, 20, 24]),
            "uptime_percent": round(random.uniform(85, 99.5), 1),
            "tasks_completed_total": random.randint(100, 250000),
            "tasks_completed_today": random.randint(0, 1500),
            "throughput_per_hour": random.randint(10, 800),
            "avg_battery_swap_minutes": random.choice([2, 5, 8, 10, 15]),
            "zone_map": random.sample(["Warehouse A", "Warehouse B", "Loading Dock", "Assembly Line", "Packing Area", "Cold Storage", "Outdoor Yard", "Charging Room"], k=random.randint(2, 5)),
            "charging_stations": max(1, count // random.randint(2, 5)),
            "incidents_last_30_days": random.randint(0, 8),
            "safety_zones_configured": random.choice([True, True, False]),
            "fleet_management_software": random.choice(["AWS RoboMaker", "MiR Fleet", "OTTO Fleet Manager", "VDA 5050 Controller", "In-house Fleet OS", "ROS 2 Fleet"]),
            "api_integration": random.choice(["WMS", "ERP", "MES", "SCADA", "Custom API", "None"]),
            "currency": "SAR",
            "monthly_operating_cost": round(count * random.uniform(1500, 9000), 2),
            "status": status or random.choice(["planning", "pilot", "active", "active", "active", "scaling", "paused", "retired"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 120))),
        }

    @keyword("Generate Sensor Calibration")
    def generate_sensor_calibration(self, robot=None, sensor_type=None, technician_name=None, status=None):
        """Generates a robot sensor calibration record with tolerances, result and next due.

        Arguments:
        - ``robot`` (default ``None``): Optional robot value; the default or a generated value is used when omitted.
        - ``sensor_type`` (default ``None``): Optional sensor type override; a realistic value is chosen when omitted.
        - ``technician_name`` (default ``None``): Optional technician name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``calibration_id``, ``calibration_number``, ``robot_id``, ``robot_code``, ``robot_name``, ``sensor_type``, ``sensor_serial``, ``calibration_date``, ``calibration_type``, ``technician_name``, ``method``, ``offset_x``, ``offset_y``, ``offset_z``, ``tolerance``, ``max_error``, ``passed``, ``result``, ``corrective_action``, ``certificate_number``, ``next_calibration_due``, ``days_until_due``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sensor Calibration |
        """
        robot = robot or self.generate_robot()
        sensor_type = sensor_type or random.choice(robot.get("sensors", self.SENSORS))
        if sensor_type not in self.SENSORS:
            sensor_type = random.choice(self.SENSORS)
        day = date.today() - timedelta(days=random.randint(0, 30))
        passed = random.choice([True, True, True, False])
        next_due = day + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "calibration_id": f"rcal_{secrets.token_hex(4)}",
            "calibration_number": f"CAL-{day.year}-{random.randint(10000, 99999)}",
            "robot_id": robot.get("robot_id"),
            "robot_code": robot.get("robot_code"),
            "robot_name": robot.get("name"),
            "sensor_type": sensor_type,
            "sensor_serial": f"SEN-{random.randint(100000, 999999)}",
            "calibration_date": day.isoformat(),
            "calibration_type": random.choice(["Routine", "Post-Repair", "Annual", "Precision Mode", "After Impact", "New Installation"]),
            "technician_name": technician_name or self._person(),
            "method": random.choice(["Reference Target", "Checkerboard", "Known Weight", "Laser Tracker", "CMM", "Manufacturer Procedure"]),
            "offset_x": round(random.uniform(-2.0, 2.0), 3),
            "offset_y": round(random.uniform(-2.0, 2.0), 3),
            "offset_z": round(random.uniform(-2.0, 2.0), 3),
            "tolerance": random.choice([0.1, 0.25, 0.5, 1.0, 2.0]),
            "max_error": round(random.uniform(0.01, 2.5), 3),
            "passed": passed,
            "result": "pass" if passed else "fail",
            "corrective_action": None if passed else random.choice(["Recalibrated", "Sensor replaced", "Firmware updated", "Mount tightened", "Retest scheduled"]),
            "certificate_number": f"CC-{random.randint(100000, 999999)}" if passed else None,
            "next_calibration_due": next_due.isoformat(),
            "days_until_due": (next_due - date.today()).days,
            "status": status or ("completed" if passed else random.choice(["failed", "retest_required", "sensor_replaced"])),
            "notes": random.choice(["", "Within spec", "Drift detected", "Clean lens first", "Repeat before production"]),
        }

    @keyword("Generate Maintenance Work Order")
    def generate_maintenance_work_order(self, robot=None, maintenance_type=None, priority=None, status=None, technician_name=None):
        """Generates a robotics maintenance order with schedule, parts, downtime and cost.

        Arguments:
        - ``robot`` (default ``None``): Optional robot value; the default or a generated value is used when omitted.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``technician_name`` (default ``None``): Optional technician name override.

        Returns:
        Dictionary with keys: ``work_order_id``, ``order_number``, ``robot_id``, ``robot_code``, ``robot_name``, ``robot_type``, ``site``, ``maintenance_type``, ``priority``, ``description``, ``reported_at``, ``scheduled_at``, ``estimated_duration_hours``, ``completed_at``, ``downtime_hours``, ``technician_name``, ``parts_replaced``, ``firmware_before``, ``firmware_after``, ``labor_cost``, ``parts_cost``, ``total_cost``, ``currency``, ``warranty_claim``, ``safety_check_passed``, ``production_impact``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Maintenance Work Order |
        """
        robot = robot or self.generate_robot()
        maintenance_type = maintenance_type or random.choice(self.MAINTENANCE_TYPES)
        if maintenance_type not in self.MAINTENANCE_TYPES:
            maintenance_type = random.choice(self.MAINTENANCE_TYPES)
        priority = priority or random.choice(["low", "normal", "normal", "high", "urgent"])
        reported = self._now() - timedelta(hours=random.randint(1, 120))
        scheduled = reported + timedelta(hours=random.randint(1, 72))
        duration = random.randint(1, 10)
        status = status or random.choice(["planned", "scheduled", "in_progress", "completed", "completed", "waiting_parts", "cancelled"])
        completed = scheduled + timedelta(hours=duration) if status == "completed" else None
        labor = round(duration * random.uniform(120, 450), 2)
        parts_cost = round(random.uniform(0, 3500), 2) if maintenance_type not in ("Firmware Update", "Software Update") else 0.0
        return {
            "work_order_id": f"rmwo_{secrets.token_hex(4)}",
            "order_number": f"MWO-{reported.year}-{random.randint(10000, 99999)}",
            "robot_id": robot.get("robot_id"),
            "robot_code": robot.get("robot_code"),
            "robot_name": robot.get("name"),
            "robot_type": robot.get("robot_type"),
            "site": robot.get("site"),
            "maintenance_type": maintenance_type,
            "priority": priority,
            "description": f"{maintenance_type} for {robot.get('name')}",
            "reported_at": self._iso(reported),
            "scheduled_at": self._iso(scheduled),
            "estimated_duration_hours": duration,
            "completed_at": self._iso(completed) if completed else None,
            "downtime_hours": round(duration if status == "completed" else random.uniform(0.5, 6.0), 1),
            "technician_name": technician_name or self._person(),
            "parts_replaced": random.sample(["Battery pack", "Gripper", "LiDAR unit", "Camera module", "Motor", "Wheel assembly", "Safety scanner", "Controller board", "Cable harness"], k=random.randint(0, 3)) if parts_cost > 0 else [],
            "firmware_before": robot.get("firmware_version"),
            "firmware_after": f"{random.randint(1, 6)}.{random.randint(0, 9)}.{random.randint(0, 9)}" if "Firmware" in maintenance_type else None,
            "labor_cost": labor,
            "parts_cost": parts_cost,
            "total_cost": round(labor + parts_cost, 2),
            "currency": "SAR",
            "warranty_claim": random.choice([False, False, True]),
            "safety_check_passed": random.choice([True, True, None]),
            "production_impact": random.choice(["none", "low", "moderate", "high"]) if random.random() < 0.7 else "none",
            "status": status,
            "notes": random.choice(["", "Perform during shift change", "Backup robot assigned", "Update maintenance log", "Test cycle after repair"]),
        }

    @keyword("Generate Safety Incident")
    def generate_safety_incident(self, robot=None, severity=None, incident_type=None, status=None):
        """Generates a robot safety incident with severity, root cause, actions and reporting.

        Arguments:
        - ``robot`` (default ``None``): Optional robot value; the default or a generated value is used when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``incident_type`` (default ``None``): Optional incident type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``incident_number``, ``robot_id``, ``robot_code``, ``robot_name``, ``robot_type``, ``site``, ``zone``, ``incident_type``, ``severity``, ``description``, ``occurred_at``, ``detected_by``, ``resolved_at``, ``human_injury``, ``injury_description``, ``property_damage``, ``damage_cost``, ``emergency_stop_triggered``, ``robot_stopped``, ``root_cause``, ``corrective_actions``, ``investigation_status``, ``reported_to_authority``, ``report_reference``, ``lost_work_hours``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Safety Incident |
        """
        robot = robot or self.generate_robot()
        severity = severity or random.choice(["near_miss", "minor", "minor", "moderate", "major", "critical"])
        incident_type = incident_type or random.choice(self.INCIDENT_TYPES)
        if incident_type not in self.INCIDENT_TYPES:
            incident_type = random.choice(self.INCIDENT_TYPES)
        occurred = self._now() - timedelta(hours=random.randint(1, 240))
        resolved = occurred + timedelta(hours=random.randint(1, 12)) if random.random() < 0.6 else None
        return {
            "incident_id": f"rinc_{secrets.token_hex(4)}",
            "incident_number": f"INC-{occurred.year}-{random.randint(10000, 99999)}",
            "robot_id": robot.get("robot_id"),
            "robot_code": robot.get("robot_code"),
            "robot_name": robot.get("name"),
            "robot_type": robot.get("robot_type"),
            "site": robot.get("site"),
            "zone": robot.get("zone"),
            "incident_type": incident_type,
            "severity": severity,
            "description": f"Robot {robot.get('name')} experienced {incident_type.lower()} in {robot.get('zone')}.",
            "occurred_at": self._iso(occurred),
            "detected_by": random.choice(["Robot Sensor", "Operator", "Supervisor", "CCTV", "Safety PLC", "Colleague"]),
            "resolved_at": self._iso(resolved) if resolved else None,
            "human_injury": severity in ("major", "critical") and random.choice([True, False]) or severity == "moderate" and random.choice([True, False]),
            "injury_description": random.choice(["None", "None", "Minor bruise", "Cut requiring first aid", "Sprain"]) if severity not in ("major", "critical") else random.choice(["Fracture", "Burn", "Hospitalization", "Laceration"]),
            "property_damage": severity in ("moderate", "major", "critical") and random.choice([True, False]),
            "damage_cost": round(random.uniform(0, 250000), 2) if severity in ("moderate", "major", "critical") else 0.0,
            "emergency_stop_triggered": random.choice([True, True, False]),
            "robot_stopped": True,
            "root_cause": random.choice(["Human entered safety zone", "Sensor misdetection", "Path planning error", "Speed limit not enforced", "Maintenance lockout failure", "Obstacle not detected", "Software bug", "Battery failure", "Training gap"]),
            "corrective_actions": random.sample(["Retrain staff", "Update safety zone map", "Replace sensor", "Reduce robot speed", "Add physical barrier", "Update firmware", "Review SOP", "Add warning signage"], k=random.randint(1, 4)),
            "investigation_status": random.choice(["open", "in_progress", "completed", "completed", "closed"]),
            "reported_to_authority": severity in ("major", "critical") or random.choice([False, False, True]),
            "report_reference": f"SAFE-{random.randint(100000, 999999)}" if random.random() < 0.7 else None,
            "lost_work_hours": random.randint(0, 80),
            "currency": "SAR",
            "status": status or random.choice(["reported", "investigating", "investigating", "resolved", "closed", "reopened"]),
            "notes": random.choice(["", "Safety briefing scheduled", "Camera footage reviewed", "Robot back in service after check", "Awaiting management sign-off"]),
        }

    @keyword("Generate Software Deployment")
    def generate_software_deployment(self, robot=None, fleet=None, version=None, status=None):
        """Generates a robot software/firmware deployment with rollout, changelog and rollback.

        Arguments:
        - ``robot`` (default ``None``): Optional robot value; the default or a generated value is used when omitted.
        - ``fleet`` (default ``None``): Optional fleet value; the default or a generated value is used when omitted.
        - ``version`` (default ``None``): Optional version value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``deployment_id``, ``deployment_code``, ``robot_id``, ``robot_name``, ``fleet_id``, ``fleet_name``, ``target_robots``, ``version``, ``previous_version``, ``update_type``, ``rollout_percent``, ``rollout_batch``, ``scheduled_at``, ``started_at``, ``completed_at``, ``succeeded_robots``, ``failed_robots``, ``changelog``, ``validation_tests_passed``, ``rollback_available``, ``rollback_at``, ``approved_by``, ``deployed_by``, ``downtime_minutes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Software Deployment |
        """
        robot = robot or (None if fleet else self.generate_robot())
        target_count = int((fleet or {}).get("robots_count", 1))
        rollout = int(random.choice([10, 25, 50, 75, 100]))
        deployed = self._now() - timedelta(hours=random.randint(1, 120))
        version = version or f"{random.randint(1, 6)}.{random.randint(0, 9)}.{random.randint(0, 9)}"
        deployment_status = status or random.choice(["scheduled", "scheduled", "in_progress", "in_progress", "completed", "completed", "failed", "rolled_back"])
        return {
            "deployment_id": f"rdep_{secrets.token_hex(4)}",
            "deployment_code": f"DEP-{random.randint(1000, 9999)}",
            "robot_id": robot.get("robot_id") if robot else None,
            "robot_name": robot.get("name") if robot else None,
            "fleet_id": (fleet or {}).get("deployment_id"),
            "fleet_name": (fleet or {}).get("name"),
            "target_robots": target_count,
            "version": version,
            "previous_version": robot.get("firmware_version", "1.0.0") if robot else f"1.{random.randint(0, 8)}.{random.randint(0, 8)}",
            "update_type": random.choice(["Firmware", "Software", "Safety Patch", "AI Model", "Navigation Stack", "OS Update"]),
            "rollout_percent": rollout,
            "rollout_batch": random.choice(["Pilot", "Phase 1", "Phase 2", "Full Fleet"]),
            "scheduled_at": self._iso(deployed + timedelta(hours=random.randint(1, 24))),
            "started_at": self._iso(deployed) if deployment_status not in ("scheduled",) else None,
            "completed_at": self._iso(deployed + timedelta(hours=random.randint(1, 8))) if deployment_status == "completed" else None,
            "succeeded_robots": int(target_count * rollout / 100.0) if deployment_status == "completed" else random.randint(0, target_count),
            "failed_robots": random.randint(0, max(1, target_count // 10)) if deployment_status in ("failed", "rolled_back") else 0,
            "changelog": random.sample(["Improved obstacle detection", "Reduced battery consumption", "New safety zone support", "Faster path planning", "Bug fixes", "Updated voice prompts", "New fleet API", "Security patch"], k=random.randint(2, 5)),
            "validation_tests_passed": random.choice([True, True, False]) if deployment_status == "completed" else None,
            "rollback_available": True,
            "rollback_at": self._iso(deployed + timedelta(hours=random.randint(2, 10))) if deployment_status == "rolled_back" else None,
            "approved_by": self._person(),
            "deployed_by": self._person(),
            "downtime_minutes": random.randint(0, 120),
            "status": deployment_status,
            "notes": random.choice(["", "Deploy during night shift", "Monitor for 24 hours", "Safety team approval required", "Robots resume after validation"]),
        }

    @keyword("Generate Robot Energy Report")
    def generate_robot_energy_report(self, robot=None, period_days=None, report_date=None):
        """Generates a robot energy/utilization report with charging, kWh, cost and idle time.

        Arguments:
        - ``robot`` (default ``None``): Optional robot value; the default or a generated value is used when omitted.
        - ``period_days`` (default ``None``): Optional number of days covered by the report.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``robot_id``, ``robot_code``, ``robot_name``, ``robot_type``, ``site``, ``period_start``, ``period_end``, ``period_days``, ``operating_hours``, ``idle_hours``, ``charging_hours``, ``downtime_hours``, ``utilization_percent``, ``tasks_completed``, ``distance_traveled_km``, ``charging_cycles``, ``battery_health_percent``, ``energy_consumed_kwh``, ``energy_per_task_kwh``, ``energy_cost``, ``price_per_kwh``, ``currency``, ``co2_kg``, ``peak_power_kw``, ``compared_to_previous_period_percent``, ``efficiency_rating``, ``maintenance_recommended``, ``status``.

        Example:
        | ${result}= | Generate Robot Energy Report |
        """
        robot = robot or self.generate_robot()
        days = int(period_days) if period_days is not None else random.choice([1, 7, 30, 90])
        end = date.fromisoformat(str(report_date)[:10]) if report_date else date.today()
        start = end - timedelta(days=max(1, days))
        operating_hours = round(days * random.uniform(4, 22), 1)
        idle_hours = round(days * random.uniform(0, 10), 1)
        charging_hours = round(days * random.uniform(0.5, 4), 1)
        kwh = round(operating_hours * random.uniform(0.3, 8.0) + charging_hours * random.uniform(1.0, 15.0), 2)
        price_per_kwh = round(random.uniform(0.18, 0.42), 2)
        return {
            "report_id": f"rerg_{secrets.token_hex(4)}",
            "report_number": f"ER-{end.year}-{random.randint(1000, 9999)}",
            "robot_id": robot.get("robot_id"),
            "robot_code": robot.get("robot_code"),
            "robot_name": robot.get("name"),
            "robot_type": robot.get("robot_type"),
            "site": robot.get("site"),
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "period_days": days,
            "operating_hours": operating_hours,
            "idle_hours": idle_hours,
            "charging_hours": charging_hours,
            "downtime_hours": round(days * random.uniform(0, 3), 1),
            "utilization_percent": round(operating_hours * 100.0 / max(1.0, days * 24), 1),
            "tasks_completed": random.randint(0, max(1, days * 120)),
            "distance_traveled_km": round(operating_hours * random.uniform(0.2, 4.0), 1) if robot.get("max_speed_ms") else 0.0,
            "charging_cycles": random.randint(0, max(1, days * 3)),
            "battery_health_percent": round(random.uniform(75, 100), 1) if robot.get("battery_capacity_wh") else None,
            "energy_consumed_kwh": kwh,
            "energy_per_task_kwh": round(kwh / max(1, random.randint(1, 50) * days), 3),
            "energy_cost": round(kwh * price_per_kwh, 2),
            "price_per_kwh": price_per_kwh,
            "currency": "SAR",
            "co2_kg": round(kwh * random.uniform(0.3, 0.65), 2),
            "peak_power_kw": round(random.uniform(0.5, 45), 2),
            "compared_to_previous_period_percent": round(random.uniform(-15, 15), 1),
            "efficiency_rating": random.choice(["A", "A", "B", "B", "C", "D"]),
            "maintenance_recommended": random.choice([False, False, False, True]),
            "status": random.choice(["final", "final", "preliminary", "audited"]),
        }
