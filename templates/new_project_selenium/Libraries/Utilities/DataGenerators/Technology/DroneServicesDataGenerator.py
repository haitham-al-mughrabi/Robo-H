import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DroneServicesDataGenerator:
    """
    Robot Framework library for drone-services test data: companies, pilots,
    drones, missions, flight logs, aerial deliverables, permits, maintenance,
    pilot training and invoices.

    Generators are dynamic, derive flight duration, deliverable counts, permit
    totals and invoice totals from mission and drone records and accept optional
    explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Drone Service Company | city=Riyadh |
    | ${drone}= | Generate Drone Service Drone | model="DJI Matrice 350 RTK" |
    | ${mission}= | Generate Drone Mission | mission_type=Surveying |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MISSION_TYPES = ["Aerial Photography", "Surveying", "Mapping", "Inspection", "Agriculture Spraying", "Search and Rescue", "Delivery Test", "Event Coverage", "Thermal Inspection", "LiDAR Scanning", "Construction Progress", "Real Estate"]
    DRONE_MODELS = ["DJI Matrice 350 RTK", "DJI Mavic 3 Enterprise", "DJI Air 3", "Autel EVO II Pro", "SenseFly eBee X", "WingtraOne Gen II", "Freefly Alta X", "Skydio X10", "Parrot Anafi USA", "Elios 3"]
    DELIVERABLE_TYPES = ["Orthomosaic", "3D Model", "Point Cloud", "Thermal Map", "NDVI Map", "Contour Map", "Inspection Report", "Video", "Photos"]
    LICENSE_CLASSES = ["Recreational", "Commercial", "Advanced Operations", "BVLOS", "Night Operations", "Heavy Lift", "Agricultural", "Instructor"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Neom", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Industrial City", "Diplomatic Quarter"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["SkyView Drones", "AeroVision", "DroneWorks", "Desert Wings", "Sky Survey", "Aerial Solutions", "Flight Lab", "UAV Pros"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(DroneServicesDataGenerator.FIRST_NAMES)} {random.choice(DroneServicesDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Drone Service Mission Types")
    def get_drone_service_mission_types(self):
        """Returns supported drone mission types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Drone Service Mission Types |
        """
        return list(self.MISSION_TYPES)

    @keyword("Get Drone Service Models")
    def get_drone_models(self):
        """Returns supported drone models.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Drone Service Models |
        """
        return list(self.DRONE_MODELS)

    @keyword("Generate Drone Service Company")
    def generate_drone_service_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a drone service company with pilots, fleet, services, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``chief_pilot``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``mission_types``, ``pilot_count``, ``drone_count``, ``drone_models``, ``licenses``, ``gaca_license_number``, ``license_expiry``, ``insurance_limit_sar``, ``rtk_capable``, ``lidar_capable``, ``thermal_capable``, ``agriculture_division``, ``inspection_division``, ``mapping_software``, ``post_processing_capacity``, ``service_radius_km``, ``hourly_flight_rate``, ``per_hectare_rate``, ``photo_package_from``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Drone Service Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"dsc_{secrets.token_hex(4)}",
            "company_code": f"DSC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "operations_manager": self._person(),
            "chief_pilot": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tech Park Road', 'Industrial Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"ops_{secrets.token_hex(3)}@droneservices.example.sa",
            "website": f"https://www.drones_{secrets.token_hex(2)}.example.sa",
            "mission_types": random.sample(self.MISSION_TYPES, k=random.randint(5, 10)),
            "pilot_count": random.randint(2, 30),
            "drone_count": random.randint(2, 40),
            "drone_models": random.sample(self.DRONE_MODELS, k=random.randint(3, 7)),
            "licenses": random.sample(["GACA Commercial", "GACA BVLOS", "Night Operations", "Heavy Lift", "Agricultural", "Survey Authorization"], k=random.randint(2, 5)),
            "gaca_license_number": f"GACA-{random.randint(10000, 99999)}",
            "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "insurance_limit_sar": random.choice([1000000, 2000000, 5000000, 10000000]),
            "rtk_capable": random.choice([True, True, False]),
            "lidar_capable": random.choice([True, False]),
            "thermal_capable": random.choice([True, True, False]),
            "agriculture_division": random.choice([True, False]),
            "inspection_division": random.choice([True, True, False]),
            "mapping_software": random.sample(["Pix4D", "Agisoft Metashape", "DJI Terra", "ArcGIS Drone2Map", "RealityCapture", "QGIS"], k=random.randint(1, 4)),
            "post_processing_capacity": random.randint(2, 20),
            "service_radius_km": random.randint(20, 300),
            "hourly_flight_rate": round(random.uniform(300, 1500), 2),
            "per_hectare_rate": round(random.uniform(15, 120), 2),
            "photo_package_from": round(random.uniform(500, 3000), 2),
            "staff_count": random.randint(5, 80),
            "rating": round(random.uniform(4.1, 4.9), 1),
            "reviews_count": random.randint(10, 700),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "on_mission", "maintenance", "standby", "closed"]),
            "notes": random.choice(["", "GACA licensed", "BVLOS approved", "Mapping and inspection specialists", "RTK drones in fleet"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Drone Service Pilot")
    def generate_drone_pilot(self, company=None, name=None, license_class=None, status=None, overrides=None):
        """Generates a drone pilot with license, ratings, flight hours, specialties and contact details.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``license_class`` (default ``None``): Optional license class value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``pilot_id``, ``pilot_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``license_class``, ``license_number``, ``license_expiry``, ``ratings``, ``specialties``, ``total_flight_hours``, ``missions_completed``, ``incidents``, ``languages``, ``medical_certificate_expiry``, ``part_107_equivalent``, ``night_qualified``, ``bvlos_qualified``, ``rating``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Drone Service Pilot |
        """
        company = company or self.generate_drone_service_company()
        name = name or self._person()
        record = {
            "pilot_id": f"dspl_{secrets.token_hex(4)}",
            "pilot_code": f"PILOT-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@drone-pilot.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "license_class": license_class or random.choice(self.LICENSE_CLASSES),
            "license_number": f"PIL-{random.randint(100000, 999999)}",
            "license_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "ratings": random.sample(["Day Operations", "Night Operations", "BVLOS", "Populated Area", "Heavy Lift", "Agricultural Spraying", "Thermal", "LiDAR"], k=random.randint(1, 4)),
            "specialties": random.sample(self.MISSION_TYPES, k=random.randint(2, 5)),
            "total_flight_hours": round(random.uniform(20, 2500), 1),
            "missions_completed": random.randint(10, 1500),
            "incidents": random.randint(0, 3),
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 3)),
            "medical_certificate_expiry": self._date_from_days(random.randint(30, 500)).isoformat(),
            "part_107_equivalent": random.choice([True, True, False]),
            "night_qualified": random.choice([True, True, False]),
            "bvlos_qualified": random.choice([True, False]),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "on_mission", "standby", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Mapping specialist", "Inspection expert", "Night operations", "LiDAR trained"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Drone Service Drone")
    def generate_drone(self, company=None, model=None, category=None, status=None, overrides=None):
        """Generates a drone with model, category, serial, payload, flight time, firmware and maintenance dates.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``model`` (default ``None``): Optional model override.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``drone_id``, ``drone_code``, ``company_id``, ``company_name``, ``model``, ``manufacturer``, ``category``, ``serial_number``, ``registration_number``, ``registration_expiry``, ``max_payload_kg``, ``max_takeoff_weight_kg``, ``max_flight_minutes``, ``max_speed_ms``, ``max_wind_resistance_ms``, ``transmission_range_km``, ``camera_megapixels``, ``thermal_camera``, ``lidar_sensor``, ``rtk_gps``, ``obstacle_avoidance``, ``ip_rating``, ``battery_count``, ``firmware_version``, ``purchase_date``, ``purchase_price``, ``total_flight_hours``, ``last_maintenance_date``, ``next_maintenance_date``, ``condition``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Drone Service Drone |
        """
        company = company or self.generate_drone_service_company()
        model = model or random.choice(company.get("drone_models", self.DRONE_MODELS))
        record = {
            "drone_id": f"dsd_{secrets.token_hex(4)}",
            "drone_code": f"UAV-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "model": model,
            "manufacturer": model.split()[0],
            "category": category or random.choice(["Multirotor", "Fixed-wing", "VTOL", "Agricultural", "Indoor", "Heavy Lift", "Racing"]),
            "serial_number": f"UAV-{secrets.token_hex(5).upper()}",
            "registration_number": f"GACA-UAV-{random.randint(10000, 99999)}",
            "registration_expiry": self._date_from_days(random.randint(60, 900)).isoformat(),
            "max_payload_kg": round(random.uniform(0.5, 20.0), 1),
            "max_takeoff_weight_kg": round(random.uniform(1.0, 45.0), 1),
            "max_flight_minutes": random.choice([25, 35, 40, 45, 55, 60]),
            "max_speed_ms": round(random.uniform(12, 28), 1),
            "max_wind_resistance_ms": round(random.uniform(8, 18), 1),
            "transmission_range_km": random.choice([5, 8, 10, 15, 20, 30]),
            "camera_megapixels": random.choice([20, 24, 45, 50, 61, 102]),
            "thermal_camera": random.choice([True, True, False]),
            "lidar_sensor": random.choice([True, False]),
            "rtk_gps": random.choice([True, True, False]),
            "obstacle_avoidance": random.choice([True, True, False]),
            "ip_rating": random.choice(["IP43", "IP45", "IP54", "IP55", "IP67"]),
            "battery_count": random.randint(2, 8),
            "firmware_version": f"{random.randint(1, 6)}.{random.randint(0, 12)}.{random.randint(0, 8)}",
            "purchase_date": self._date_from_days(-random.randint(30, 1500)).isoformat(),
            "purchase_price": round(random.uniform(4000, 95000), 2),
            "total_flight_hours": round(random.uniform(5, 900), 1),
            "last_maintenance_date": self._date_from_days(-random.randint(1, 90)).isoformat(),
            "next_maintenance_date": self._date_from_days(random.randint(5, 90)).isoformat(),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Fair"]),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["ready", "ready", "ready", "on_mission", "charging", "maintenance", "grounded", "retired"]),
            "notes": random.choice(["", "RTK equipped", "Thermal payload", "Backup drone", "New firmware"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Drone Mission")
    def generate_drone_mission(self, company=None, drone=None, pilot=None, mission_type=None, mission_date=None, location=None, area_hectares=None, status=None, overrides=None):
        """Generates a drone mission with client, location, area, flight duration, altitude, cost and status.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``drone`` (default ``None``): Optional existing drone record to link or reuse.
        - ``pilot`` (default ``None``): Optional existing pilot record to link or reuse.
        - ``mission_type`` (default ``None``): Optional mission type override; a realistic value is chosen when omitted.
        - ``mission_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``area_hectares`` (default ``None``): Optional area hectares value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``mission_id``, ``mission_code``, ``company_id``, ``company_name``, ``drone_id``, ``drone_code``, ``drone_model``, ``pilot_id``, ``pilot_name``, ``mission_type``, ``date``, ``start_time``, ``location``, ``area_hectares``, ``flight_minutes``, ``flights_count``, ``max_altitude_m``, ``status``, ``customer_name``, ``weather``, ``airspace_class``, ``permit_required``, ``battery_cycles_used``, ``data_collected_gb``, ``deliverables_planned``, ``estimated_cost``, ``currency``, ``notes``.

        Example:
        | ${result}= | Generate Drone Mission |
        """
        company = company or self.generate_drone_service_company()
        drone = drone or self.generate_drone(company=company)
        pilot = pilot or self.generate_drone_pilot(company=company)
        mission_type = mission_type or random.choice(company.get("mission_types", self.MISSION_TYPES))
        day = date.fromisoformat(str(mission_date)) if mission_date else self._date_from_days(0)
        area = float(area_hectares) if area_hectares is not None else round(random.uniform(1, 800), 1)
        flight = round(random.uniform(15, 180), 1)
        rate = float(company.get("hourly_flight_rate", 600.0))
        cost = round(max(float(company.get("photo_package_from", 800.0)), flight / 60.0 * rate) + area * float(company.get("per_hectare_rate", 40.0)), 2)
        record = {
            "mission_id": f"dsm_{secrets.token_hex(4)}",
            "mission_code": f"MSN-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "drone_id": drone.get("drone_id"),
            "drone_code": drone.get("drone_code"),
            "drone_model": drone.get("model"),
            "pilot_id": pilot.get("pilot_id"),
            "pilot_name": pilot.get("name"),
            "mission_type": mission_type,
            "date": day.isoformat(),
            "start_time": random.choice(["06:00", "07:00", "08:00", "09:00", "14:00", "15:00", "16:00"]),
            "location": location or f"{random.choice(['Project Site', 'Farm', 'Construction Site', 'Solar Farm', 'Industrial Plant', 'Coastal Area'])}, {company.get('city')}",
            "area_hectares": area,
            "flight_minutes": flight,
            "flights_count": random.randint(1, 8),
            "max_altitude_m": random.choice([60, 80, 100, 120, 150]),
            "status": status,
            "customer_name": random.choice(["Saudi Properties", "Green Farms", "City Construction", "Gulf Energy", "Municipal Authority", "Industrial Corp", "Real Estate Co"]),
            "weather": random.choice(["Clear", "Clear", "Windy", "Hazy", "Cloudy"]),
            "airspace_class": random.choice(["Class G", "Restricted Permit", "Airport Zone", "Populated Area"]),
            "permit_required": random.choice([True, True, False]),
            "battery_cycles_used": random.randint(4, 32),
            "data_collected_gb": round(random.uniform(1, 240), 1),
            "deliverables_planned": random.sample(self.DELIVERABLE_TYPES, k=random.randint(1, 3)),
            "estimated_cost": cost,
            "currency": company.get("currency", "SAR"),
            "notes": random.choice(["", "Client on site", "Perfect weather", "Battery swaps planned", "Deliverables due in 3 days"]),
        }
        record["status"] = status or random.choice(["planned", "approved", "in_progress", "completed", "completed", "completed", "cancelled"])
        return self._merge_overrides(record, overrides)

    @keyword("Generate Drone Flight Log")
    def generate_flight_log(self, mission=None, drone=None, pilot=None, log_date=None, status=None, overrides=None):
        """Generates a flight log with takeoff, duration, distance, altitude, battery, incidents and status.

        Arguments:
        - ``mission`` (default ``None``): Optional existing mission record to link or reuse.
        - ``drone`` (default ``None``): Optional existing drone record to link or reuse.
        - ``pilot`` (default ``None``): Optional existing pilot record to link or reuse.
        - ``log_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``log_id``, ``log_code``, ``mission_id``, ``mission_code``, ``drone_id``, ``drone_model``, ``pilot_id``, ``pilot_name``, ``date``, ``takeoff_time``, ``duration_minutes``, ``distance_km``, ``max_altitude_m``, ``max_speed_ms``, ``battery_start_percent``, ``battery_end_percent``, ``satellites``, ``wind_speed_ms``, ``temperature_c``, ``home_distance_km``, ``flight_mode``, ``incidents``, ``preflight_check_passed``, ``mission``, ``drone``, ``pilot``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Drone Flight Log |
        """
        mission = mission or self.generate_drone_mission()
        drone = drone or mission.get("drone") or self.generate_drone(company=mission.get("company"))
        pilot = pilot or mission.get("pilot") or self.generate_drone_pilot(company=mission.get("company"))
        day = date.fromisoformat(str(log_date)) if log_date else self._date_from_days(0)
        duration = round(random.uniform(8, 45), 1)
        record = {
            "log_id": f"dsl_{secrets.token_hex(4)}",
            "log_code": f"LOG-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "mission_id": mission.get("mission_id"),
            "mission_code": mission.get("mission_code"),
            "drone_id": drone.get("drone_id"),
            "drone_model": drone.get("model"),
            "pilot_id": pilot.get("pilot_id"),
            "pilot_name": pilot.get("name"),
            "date": day.isoformat(),
            "takeoff_time": random.choice(["06:05", "07:10", "08:00", "09:15", "14:30", "16:00"]),
            "duration_minutes": duration,
            "distance_km": round(duration * random.uniform(0.3, 1.0), 2),
            "max_altitude_m": random.choice([60, 80, 100, 120, 150]),
            "max_speed_ms": round(random.uniform(8, 22), 1),
            "battery_start_percent": random.randint(80, 100),
            "battery_end_percent": random.randint(10, 45),
            "satellites": random.randint(12, 28),
            "wind_speed_ms": round(random.uniform(0.5, 9.5), 1),
            "temperature_c": random.randint(18, 44),
            "home_distance_km": round(random.uniform(0.1, 8), 2),
            "flight_mode": random.choice(["Auto", "Manual", "Waypoint", "Orbit", "Mapping", "Follow"]),
            "incidents": random.choice(["None", "None", "None", "Low battery warning", "Signal lost briefly", "Wind gust", "Returned to home"]),
            "preflight_check_passed": random.choice([True, True, True, False]),
            "mission": mission,
            "drone": drone,
            "pilot": pilot,
            "status": status or random.choice(["submitted", "submitted", "reviewed", "approved", "flagged", "archived"]),
            "notes": random.choice(["", "Smooth flight", "Battery swapped", "Data downloaded", "No incidents"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Aerial Deliverable")
    def generate_aerial_deliverable(self, mission=None, deliverable_type=None, delivery_date=None, status=None, overrides=None):
        """Generates a deliverable with type, resolution, file count, size, delivery date and status.

        Arguments:
        - ``mission`` (default ``None``): Optional existing mission record to link or reuse.
        - ``deliverable_type`` (default ``None``): Optional deliverable type override; a realistic value is chosen when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``deliverable_id``, ``deliverable_code``, ``mission_id``, ``mission_code``, ``mission_type``, ``customer_name``, ``deliverable_type``, ``resolution_cm_per_pixel``, ``coordinate_system``, ``files_count``, ``size_gb``, ``format``, ``accuracy_cm``, ``cloud_processed``, ``quality_checked``, ``delivery_method``, ``delivery_date``, ``data_retention_days``, ``mission``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Aerial Deliverable |
        """
        mission = mission or self.generate_drone_mission()
        deliverable_type = deliverable_type or random.choice(self.DELIVERABLE_TYPES)
        day = date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(random.randint(1, 14))
        area = float(mission.get("area_hectares", 50.0) or 50.0)
        files = max(1, int(area * random.uniform(1.0, 20.0)))
        size = round(random.uniform(0.5, 120.0) * (1.5 if deliverable_type in ("3D Model", "Point Cloud") else 1.0), 2)
        record = {
            "deliverable_id": f"dsdv_{secrets.token_hex(4)}",
            "deliverable_code": f"DLV-{random.randint(100000, 999999)}",
            "mission_id": mission.get("mission_id"),
            "mission_code": mission.get("mission_code"),
            "mission_type": mission.get("mission_type"),
            "customer_name": mission.get("customer_name"),
            "deliverable_type": deliverable_type,
            "resolution_cm_per_pixel": random.choice([1.0, 2.0, 2.5, 3.0, 5.0, 10.0]),
            "coordinate_system": random.choice(["WGS84 UTM 38N", "WGS84 UTM 37N", "Local Grid", "CGCS2000"]),
            "files_count": files,
            "size_gb": size,
            "format": random.choice(["GeoTIFF", "LAS", "OBJ", "PDF", "MP4", "JPG", "SHP", "DXF", "KMZ"]),
            "accuracy_cm": round(random.uniform(1.5, 15.0), 1),
            "cloud_processed": random.choice([True, True, False]),
            "quality_checked": random.choice([True, True, False]),
            "delivery_method": random.choice(["Cloud Link", "USB Drive", "Client Portal", "Email Link", "Hard Drive"]),
            "delivery_date": day.isoformat(),
            "data_retention_days": random.choice([30, 60, 90, 180, 365]),
            "mission": mission,
            "status": status or random.choice(["processing", "processing", "quality_check", "ready", "delivered", "delivered", "revision_requested", "archived"]),
            "notes": random.choice(["", "Client approved", "Cloud link sent", "High accuracy", "Revisions requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Drone Permit")
    def generate_drone_permit(self, company=None, permit_type=None, issue_date=None, status=None, overrides=None):
        """Generates a drone flight permit with type, authority, validity, fees, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``permit_type`` (default ``None``): Optional permit type override; a realistic value is chosen when omitted.
        - ``issue_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``company_id``, ``company_name``, ``permit_type``, ``authority``, ``issue_date``, ``expiry_date``, ``duration_days``, ``permit_fee``, ``vat_amount``, ``total``, ``location``, ``airspace_class``, ``max_altitude_m``, ``conditions``, ``inspection_required``, ``approved``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Drone Permit |
        """
        company = company or self.generate_drone_service_company()
        permit_type = permit_type or random.choice(["Flight Authorization", "Airspace Permit", "BVLOS Permit", "Night Flight Permit", "Populated Area Permit", "Agricultural Permit", "Event Permit", "Import Permit"])
        day = date.fromisoformat(str(issue_date)) if issue_date else self._date_from_days(0)
        duration = random.choice([7, 30, 90, 180, 365])
        fee = round(random.uniform(200, 3500), 2)
        vat = round(fee * 0.15, 2)
        record = {
            "permit_id": f"dsn_{secrets.token_hex(4)}",
            "permit_number": f"PRM-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "permit_type": permit_type,
            "authority": random.choice(["GACA", "Civil Aviation Authority", "Ministry of Interior", "Ministry of Environment", "Municipality"]),
            "issue_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "permit_fee": fee,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "location": random.choice(["Project Site", "Airport Zone", "City Area", "Industrial Zone", "Farm Area", "Coastal Zone", "Event Venue"]),
            "airspace_class": random.choice(["Class G", "Class D", "Restricted", "Controlled"]),
            "max_altitude_m": random.choice([60, 80, 100, 120, 150, 200]),
            "conditions": random.sample(["Daylight only", "Visual line of sight", "Max altitude 120m", "No flying over people", "Geo-fence required", "Safety pilot present", "Notify airport"], k=random.randint(2, 5)),
            "inspection_required": random.choice([True, False]),
            "approved": random.choice([True, True, False]),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["applied", "under_review", "approved", "active", "active", "expired", "rejected"]),
            "notes": random.choice(["", "Flight scheduled", "Geo-fence submitted", "Authority approved", "Renewal reminder set"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Drone Maintenance")
    def generate_drone_maintenance(self, company=None, drone=None, maintenance_type=None, start_date=None, hours=None, status=None, overrides=None):
        """Generates drone maintenance with duration, labor, parts, total cost, firmware check and next date.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``drone`` (default ``None``): Optional existing drone record to link or reuse.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``work_order``, ``company_id``, ``drone_id``, ``drone_code``, ``drone_model``, ``maintenance_type``, ``date``, ``technician_name``, ``hours``, ``labor_rate``, ``labor_cost``, ``parts_cost``, ``total_cost``, ``parts_replaced``, ``firmware_before``, ``firmware_after``, ``compass_calibrated``, ``flight_test_passed``, ``next_maintenance_date``, ``drone``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Drone Maintenance |
        """
        company = company or self.generate_drone_service_company()
        drone = drone or self.generate_drone(company=company)
        maintenance_type = maintenance_type or random.choice(["Propeller replacement", "Motor service", "Battery check", "Gimbal calibration", "Firmware update", "Sensor cleaning", "Airframe inspection", "Camera repair", "Landing gear repair", "RTK module check"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = float(hours) if hours is not None else round(random.uniform(0.5, 8.0), 1)
        labor_rate = round(random.uniform(120, 450), 2)
        parts = round(random.uniform(0, 8500), 2)
        record = {
            "maintenance_id": f"dsmn_{secrets.token_hex(4)}",
            "work_order": f"WO-UAV-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "drone_id": drone.get("drone_id"),
            "drone_code": drone.get("drone_code"),
            "drone_model": drone.get("model"),
            "maintenance_type": maintenance_type,
            "date": day.isoformat(),
            "technician_name": self._person(),
            "hours": duration,
            "labor_rate": labor_rate,
            "labor_cost": round(duration * labor_rate, 2),
            "parts_cost": parts,
            "total_cost": round(duration * labor_rate + parts, 2),
            "parts_replaced": random.sample(["Propellers", "Motor", "Battery", "Gimbal ribbon", "Landing gear", "Antenna", "RTK module", "Camera lens"], k=random.randint(0, 4)),
            "firmware_before": drone.get("firmware_version"),
            "firmware_after": drone.get("firmware_version"),
            "compass_calibrated": random.choice([True, True, False]),
            "flight_test_passed": random.choice([True, True, False]),
            "next_maintenance_date": (day + timedelta(days=random.choice([30, 60, 90, 180]))).isoformat(),
            "drone": drone,
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "deferred", "on_hold"]),
            "notes": random.choice(["", "Test flight passed", "Battery replaced", "Firmware updated", "Spare props ordered"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Drone Pilot Training")
    def generate_drone_pilot_training(self, company=None, pilot=None, course_name=None, training_date=None, hours=None, status=None, overrides=None):
        """Generates pilot training with course, instructor, hours, score, pass/fail and certificate data.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``pilot`` (default ``None``): Optional existing pilot record to link or reuse.
        - ``course_name`` (default ``None``): Optional course name override; a realistic value is chosen when omitted.
        - ``training_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``training_id``, ``training_code``, ``company_id``, ``pilot_id``, ``pilot_name``, ``course_name``, ``date``, ``hours``, ``instructor_name``, ``location``, ``theory_score``, ``practical_score``, ``final_score``, ``passed``, ``result``, ``certificate_issued``, ``certificate_number``, ``certificate_expiry``, ``simulator_hours``, ``flight_hours``, ``course_fee``, ``vat_amount``, ``total``, ``company``, ``pilot``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Drone Pilot Training |
        """
        company = company or self.generate_drone_service_company()
        pilot = pilot or self.generate_drone_pilot(company=company)
        course_name = course_name or random.choice(["GACA Commercial Drone License", "BVLOS Operations", "Night Operations", "Mapping & Photogrammetry", "LiDAR Operations", "Agricultural Spraying", "Thermal Inspection", "Emergency Procedures", "Drone Safety Refresher"])
        day = date.fromisoformat(str(training_date)) if training_date else self._date_from_days(None)
        duration = float(hours) if hours is not None else random.choice([4, 6, 8, 16, 24, 40])
        score = random.randint(55, 100)
        passed = score >= 70
        fee = round(random.uniform(500, 4500), 2)
        record = {
            "training_id": f"dst_{secrets.token_hex(4)}",
            "training_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "pilot_id": pilot.get("pilot_id"),
            "pilot_name": pilot.get("name"),
            "course_name": course_name,
            "date": day.isoformat(),
            "hours": duration,
            "instructor_name": self._person(),
            "location": random.choice(["Training Center", "Flight Field", "Classroom", "Simulator", "Online"]),
            "theory_score": random.randint(55, 100),
            "practical_score": score,
            "final_score": score,
            "passed": passed,
            "result": "pass" if passed else "fail",
            "certificate_issued": passed,
            "certificate_number": f"CERT-UAV-{random.randint(100000, 999999)}" if passed else None,
            "certificate_expiry": (day + timedelta(days=730)).isoformat() if passed else None,
            "simulator_hours": round(random.uniform(0, 10), 1),
            "flight_hours": round(random.uniform(2, 20), 1),
            "course_fee": fee,
            "vat_amount": round(fee * 0.15, 2),
            "total": round(fee * 1.15, 2),
            "company": company,
            "pilot": pilot,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "passed", "failed", "cancelled"]),
            "notes": random.choice(["", "Practical flight passed", "Retest required", "Certificate issued", "Night flight practice"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Drone Services Invoice")
    def generate_drone_services_invoice(self, company=None, mission=None, deliverable=None, permit=None, maintenance=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled drone-services invoice from missions, deliverables, permits and maintenance.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``mission`` (default ``None``): Optional existing mission record to link or reuse.
        - ``deliverable`` (default ``None``): Optional deliverable value; the default or a generated value is used when omitted.
        - ``permit`` (default ``None``): Optional permit value; the default or a generated value is used when omitted.
        - ``maintenance`` (default ``None``): Optional maintenance value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``mission``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Drone Services Invoice |
        """
        company = company or self.generate_drone_service_company()
        items = []
        if mission:
            items.append({"description": f"{mission.get('mission_type', 'Drone mission')} ({mission.get('flight_minutes', 0)} min)", "quantity": 1, "unit_price": float(mission.get("estimated_cost", 0.0))})
        if deliverable:
            base = 150.0 if deliverable.get("deliverable_type") in ("Photos", "Inspection Report") else 500.0
            items.append({"description": f"{deliverable.get('deliverable_type', 'Deliverable')} post-processing", "quantity": 1, "unit_price": round(base + float(deliverable.get("size_gb", 0)) * 5.0, 2)})
        if permit:
            items.append({"description": f"{permit.get('permit_type', 'Flight permit')}", "quantity": 1, "unit_price": float(permit.get("permit_fee", 0.0))})
        if maintenance:
            items.append({"description": f"{maintenance.get('maintenance_type', 'Maintenance')}", "quantity": 1, "unit_price": float(maintenance.get("total_cost", 0.0))})
        if not items:
            items.append({"description": "Drone aerial photography service", "quantity": 1, "unit_price": float(company.get("photo_package_from", 1200.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"dsi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-DSC-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": company.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=14)).isoformat(),
            "payment_method": random.choice(["Card", "Bank Transfer", "Apple Pay", "Credit Terms"]),
            "company": company,
            "mission": mission,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Deliverables attached", "Permit fee included", "Mission completed"]),
        }
        return self._merge_overrides(record, overrides)
