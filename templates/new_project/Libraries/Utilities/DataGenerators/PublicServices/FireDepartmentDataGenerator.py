import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FireDepartmentDataGenerator:
    """
    Robot Framework library for fire-department test data: departments,
    stations, firefighters, trucks, incidents, inspections, training, permits,
    hydrants and invoices.

    Generators are dynamic, derive response, risk and billing values from parent
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${department}= | Generate Fire Department | city=Riyadh |
    | ${incident}= | Generate Fire Incident | incident_type=Fire |
    | ${truck}= | Generate Fire Truck | truck_type=Engine |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    INCIDENT_TYPES = ["Fire", "Rescue", "Hazmat", "Medical", "Vehicle Accident", "Wildfire", "Building Collapse", "Flood", "Gas Leak"]
    TRUCK_TYPES = ["Engine", "Ladder", "Tanker", "Rescue", "Ambulance", "Hazmat", "Brush Truck", "Command Unit", "Aerial Platform"]
    RANKS = ["Firefighter", "Senior Firefighter", "Corporal", "Sergeant", "Lieutenant", "Captain", "Battalion Chief", "Fire Chief"]
    CERTIFICATIONS = ["Firefighter I", "Firefighter II", "Hazmat Operations", "EMT", "Paramedic", "Confined Space", "Rope Rescue", "Swift Water", "Wildland Fire"]
    BUILDING_TYPES = ["School", "Hospital", "Mall", "Warehouse", "Factory", "Hotel", "Restaurant", "Residential Tower", "Mosque"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Old Town", "Industrial Area"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(FireDepartmentDataGenerator.FIRST_NAMES)} {random.choice(FireDepartmentDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Fire Department Incident Types")
    def get_fire_department_incident_types(self):
        """Returns supported fire incident types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fire Department Incident Types |
        """
        return list(self.INCIDENT_TYPES)

    @keyword("Get Fire Department Truck Types")
    def get_fire_department_truck_types(self):
        """Returns supported fire truck types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fire Department Truck Types |
        """
        return list(self.TRUCK_TYPES)

    @keyword("Generate Fire Department")
    def generate_fire_department(self, name=None, city=None, status=None, overrides=None):
        """Generates a fire department with stations, crews, fleet, coverage, services and ratings.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``department_id``, ``department_code``, ``name``, ``fire_chief``, ``operations_director``, ``city``, ``headquarters``, ``phone``, ``emergency_number``, ``email``, ``website``, ``stations_count``, ``firefighters_count``, ``trucks_count``, ``ambulances_count``, ``coverage_area_sq_km``, ``average_response_minutes``, ``incident_types``, ``fire_prevention_team``, ``public_education_program``, ``hazmat_team``, ``rescue_team``, ``wildfire_team``, ``water_rescue``, ``emergency_operations_center``, ``hydrants_count``, ``training_center``, ``fire_safety_permits``, ``inspection_services``, ``operating_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Department |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{city} Fire Department"
        stations = random.randint(2, 28)
        record = {
            "department_id": f"fdd_{secrets.token_hex(4)}",
            "department_code": f"FD-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "fire_chief": self._person(),
            "operations_director": self._person(),
            "city": city,
            "headquarters": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Municipal Road', 'Civil Defense Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "emergency_number": "998",
            "email": f"info_{secrets.token_hex(3)}@firedepartment.example.sa",
            "website": f"https://www.fire_{secrets.token_hex(2)}.example.sa",
            "stations_count": stations,
            "firefighters_count": random.randint(stations * 12, stations * 45),
            "trucks_count": random.randint(stations * 2, stations * 6),
            "ambulances_count": random.randint(1, stations * 2),
            "coverage_area_sq_km": round(random.uniform(50, 2400), 1),
            "average_response_minutes": round(random.uniform(4.0, 12.0), 1),
            "incident_types": random.sample(self.INCIDENT_TYPES, k=random.randint(4, 8)),
            "fire_prevention_team": True,
            "public_education_program": random.choice([True, True, False]),
            "hazmat_team": random.choice([True, True, False]),
            "rescue_team": random.choice([True, True, False]),
            "wildfire_team": random.choice([False, False, True]),
            "water_rescue": random.choice([True, False]),
            "emergency_operations_center": True,
            "hydrants_count": random.randint(200, 8000),
            "training_center": random.choice([True, True, False]),
            "fire_safety_permits": True,
            "inspection_services": True,
            "operating_hours": "24/7",
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 900),
            "currency": "SAR",
            "status": status or random.choice(["operational", "operational", "operational", "standby", "high_alert", "training"]),
            "notes": random.choice(["", "Rapid response coverage", "Public safety day monthly", "New station planned", "Regional mutual aid"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fire Station")
    def generate_fire_station(self, department=None, station_name=None, district=None, status=None, overrides=None):
        """Generates a fire station with district, bays, crew, equipment, coverage and response time.

        Arguments:
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``station_name`` (default ``None``): Optional station name override; a realistic value is chosen when omitted.
        - ``district`` (default ``None``): Optional district value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``station_id``, ``station_code``, ``department_id``, ``department_name``, ``name``, ``district``, ``city``, ``address``, ``phone``, ``station_type``, ``bays_count``, ``trucks_count``, ``ambulances_count``, ``crew_per_shift``, ``shifts_count``, ``firefighters_total``, ``coverage_radius_km``, ``average_response_minutes``, ``open_24_hours``, ``training_room``, ``gym``, ``dormitory``, ``kitchen``, ``inspection_bay``, ``fuel_depot``, ``helipad``, ``opened_year``, ``station_rating``, ``department``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Station |
        """
        department = department or self.generate_fire_department()
        district = district or random.choice(self.DISTRICTS)
        station_name = station_name or f"{district} Fire Station"
        bays = random.randint(2, 12)
        record = {
            "station_id": f"fds_{secrets.token_hex(4)}",
            "station_code": f"STN-{random.randint(10, 99)}",
            "department_id": department.get("department_id"),
            "department_name": department.get("name"),
            "name": station_name,
            "district": district,
            "city": department.get("city", random.choice(self.CITIES)),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'District Road', 'Main Street'])}, {district}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "station_type": random.choice(["Main Station", "Sub Station", "Rescue Station", "Airport Station", "Industrial Station", "Volunteer Station"]),
            "bays_count": bays,
            "trucks_count": random.randint(1, bays),
            "ambulances_count": random.randint(0, 3),
            "crew_per_shift": random.randint(6, 30),
            "shifts_count": random.choice([3, 4]),
            "firefighters_total": 0,
            "coverage_radius_km": round(random.uniform(3, 20), 1),
            "average_response_minutes": round(float(department.get("average_response_minutes", 7.5)) * random.uniform(0.85, 1.15), 1),
            "open_24_hours": True,
            "training_room": random.choice([True, True, False]),
            "gym": random.choice([True, False]),
            "dormitory": True,
            "kitchen": True,
            "inspection_bay": random.choice([True, False]),
            "fuel_depot": random.choice([True, False]),
            "helipad": random.choice([False, False, True]),
            "opened_year": random.randint(1985, 2024),
            "station_rating": random.choice(["A", "A", "B+", "Excellent", "Good"]),
            "department": department,
            "status": status or random.choice(["open", "open", "open", "standby", "training", "maintenance"]),
            "notes": random.choice(["", "Response unit for industrial zone", "Recently renovated", "New bay added", "Public safety center"]),
        }
        record["firefighters_total"] = record["crew_per_shift"] * record["shifts_count"]
        return self._merge_overrides(record, overrides)

    @keyword("Generate Firefighter")
    def generate_firefighter(self, department=None, station=None, name=None, rank=None, status=None, overrides=None):
        """Generates a firefighter profile with rank, certifications, shift, experience and contact.

        Arguments:
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``rank`` (default ``None``): Optional rank value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``firefighter_id``, ``badge_number``, ``department_id``, ``station_id``, ``station_name``, ``name``, ``rank``, ``email``, ``phone``, ``shift``, ``certifications``, ``years_experience``, ``specialties``, ``driving_license``, ``languages``, ``incidents_responded``, ``awards_count``, ``joined_date``, ``medical_clearance``, ``department``, ``station``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Firefighter |
        """
        department = department or self.generate_fire_department()
        station = station or self.generate_fire_station(department=department)
        name = name or self._person()
        rank = rank or random.choice(self.RANKS)
        record = {
            "firefighter_id": f"fdf_{secrets.token_hex(4)}",
            "badge_number": f"FF-{random.randint(10000, 99999)}",
            "department_id": department.get("department_id"),
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "name": name,
            "rank": rank,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@fire.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "shift": random.choice(["A", "B", "C", "D", "Day", "On-call"]),
            "certifications": random.sample(self.CERTIFICATIONS, k=random.randint(2, 6)),
            "years_experience": random.randint(1, 35),
            "specialties": random.sample(["Firefighting", "Hazmat", "Rescue", "Paramedic", "Fire Prevention", "Wildland", "Training", "Dive Rescue"], k=random.randint(1, 4)),
            "driving_license": random.choice(["Light", "Heavy", "Fire Truck", "All"]),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "incidents_responded": random.randint(20, 4500),
            "awards_count": random.randint(0, 8),
            "joined_date": (self._now().date() - timedelta(days=random.randint(60, 9000))).isoformat(),
            "medical_clearance": random.choice([True, True, False]),
            "department": department,
            "station": station,
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "retired"]),
            "notes": random.choice(["", "Rescue team member", "Paramedic", "Driver certified", "Trainer"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fire Truck")
    def generate_fire_truck(self, department=None, station=None, truck_type=None, year=None, status=None, overrides=None):
        """Generates a fire truck with type, capacity, mileage, maintenance dates and status.

        Arguments:
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``truck_type`` (default ``None``): Optional fire truck type override.
        - ``year`` (default ``None``): Optional vehicle model year.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``truck_id``, ``truck_code``, ``department_id``, ``station_id``, ``station_name``, ``truck_type``, ``name``, ``make``, ``model``, ``year``, ``age_years``, ``license_plate``, ``vin``, ``seats``, ``pump_capacity_gpm``, ``water_tank_liters``, ``foam_tank_liters``, ``ladder_length_m``, ``mileage_km``, ``engine_hours``, ``fuel_type``, ``equipment``, ``last_service_date``, ``next_service_date``, ``department``, ``station``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Truck |
        """
        department = department or self.generate_fire_department()
        station = station or self.generate_fire_station(department=department)
        truck_type = truck_type or random.choice(self.TRUCK_TYPES)
        year = int(year) if year is not None else random.randint(2010, 2026)
        last_service = self._now().date() - timedelta(days=random.randint(10, 180))
        record = {
            "truck_id": f"fdt_{secrets.token_hex(4)}",
            "truck_code": f"TRK-{random.randint(10, 99)}",
            "department_id": department.get("department_id"),
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "truck_type": truck_type,
            "name": f"{truck_type} {random.randint(1, 40)}",
            "make": random.choice(["Pierce", "E-One", "Mercedes", "Volvo", "Scania", "MAN", "Rosenbauer", "Oshkosh"]),
            "model": f"{truck_type[:3].upper()}-{random.randint(100, 999)}",
            "year": year,
            "age_years": max(0, self._now().year - year),
            "license_plate": f"{random.randint(1000, 9999)}-{random.choice(['ABC', 'FIR', 'RES', 'TRK'])}",
            "vin": f"VIN-{secrets.token_hex(6).upper()}",
            "seats": random.randint(2, 10),
            "pump_capacity_gpm": random.choice([750, 1000, 1250, 1500, 2000, 2500]) if truck_type in ("Engine", "Ladder", "Tanker", "Brush Truck", "Aerial Platform") else None,
            "water_tank_liters": random.choice([500, 1000, 2000, 3000, 5000, 10000]) if truck_type in ("Engine", "Tanker", "Brush Truck", "Ladder") else None,
            "foam_tank_liters": random.choice([0, 50, 100, 200]) if truck_type in ("Engine", "Hazmat", "Tanker") else 0,
            "ladder_length_m": random.choice([18, 24, 30, 37, 45]) if truck_type in ("Ladder", "Aerial Platform") else None,
            "mileage_km": random.randint(2000, 260000),
            "engine_hours": random.randint(100, 12000),
            "fuel_type": random.choice(["Diesel", "Gasoline", "Hybrid"]),
            "equipment": random.sample(["Hoses", "Pump", "Ladders", "Jaws of Life", "SCBA", "Thermal Camera", "Extrication Kit", "Hazmat Kit", "Defibrillator"], k=random.randint(4, 8)),
            "last_service_date": last_service.isoformat(),
            "next_service_date": (last_service + timedelta(days=random.choice([90, 180, 365]))).isoformat(),
            "department": department,
            "station": station,
            "status": status or random.choice(["available", "available", "available", "on_call", "maintenance", "reserve", "out_of_service"]),
            "notes": random.choice(["", "Front-line unit", "Reserve truck", "New equipment installed", "Due for pump test"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fire Incident")
    def generate_fire_incident(self, department=None, station=None, truck=None, incident_type=None, severity=None, incident_date=None, status=None, overrides=None):
        """Generates a fire incident with severity, response times, dispatched units, damage and status.

        Arguments:
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``truck`` (default ``None``): Optional truck value; the default or a generated value is used when omitted.
        - ``incident_type`` (default ``None``): Optional incident type override.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``incident_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``incident_id``, ``incident_number``, ``department_id``, ``station_id``, ``station_name``, ``lead_truck_id``, ``lead_truck_code``, ``incident_type``, ``severity``, ``date``, ``reported_at``, ``dispatch_at``, ``arrival_at``, ``controlled_at``, ``response_minutes``, ``control_minutes``, ``district``, ``address``, ``units_dispatched``, ``firefighters_on_scene``, ``people_rescued``, ``casualties``, ``injuries``, ``property_damage_sar``, ``cause``, ``alarm_triggered``, ``hazmat_involved``, ``investigation_open``, ``department``, ``station``, ``truck``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Incident |
        """
        department = department or self.generate_fire_department()
        station = station or self.generate_fire_station(department=department)
        truck = truck or self.generate_fire_truck(department=department, station=station)
        incident_type = incident_type or random.choice(department.get("incident_types", self.INCIDENT_TYPES))
        severity = severity or random.choice(["Low", "Low", "Medium", "Medium", "High", "Critical"])
        day = date.fromisoformat(str(incident_date)) if incident_date else self._date_from_days(-random.randint(0, 30))
        reported = datetime(day.year, day.month, day.day, random.randint(0, 23), random.randint(0, 59), tzinfo=timezone.utc)
        response = round(random.uniform(3.0, 14.0), 1)
        controlled = round(response + random.uniform(8.0, 180.0), 1)
        units = {"Low": 1, "Medium": 2, "High": 4, "Critical": 6}.get(severity, 2)
        record = {
            "incident_id": f"fdi_{secrets.token_hex(4)}",
            "incident_number": f"INC-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "department_id": department.get("department_id"),
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "lead_truck_id": truck.get("truck_id"),
            "lead_truck_code": truck.get("truck_code"),
            "incident_type": incident_type,
            "severity": severity,
            "date": day.isoformat(),
            "reported_at": self._iso(reported),
            "dispatch_at": self._iso(reported + timedelta(minutes=random.randint(0, 2))),
            "arrival_at": self._iso(reported + timedelta(minutes=response)),
            "controlled_at": self._iso(reported + timedelta(minutes=controlled)),
            "response_minutes": response,
            "control_minutes": controlled,
            "district": station.get("district"),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Market Street'])}, {station.get('district')}",
            "units_dispatched": units,
            "firefighters_on_scene": units * random.randint(3, 6),
            "people_rescued": random.randint(0, 12),
            "casualties": random.randint(0, 3),
            "injuries": random.randint(0, 8),
            "property_damage_sar": round(random.uniform(0, 2500000), 2),
            "cause": random.choice(["Electrical", "Cooking", "Heating", "Smoking", "Arson", "Gas leak", "Vehicle", "Unknown", "Lightning"]),
            "alarm_triggered": random.choice(["Smoke detector", "Sprinkler", "Manual call", "Emergency call", "Automatic alarm"]),
            "hazmat_involved": incident_type == "Hazmat",
            "investigation_open": severity in ("High", "Critical") and random.choice([True, False]),
            "department": department,
            "station": station,
            "truck": truck,
            "status": status or random.choice(["reported", "dispatched", "on_scene", "controlled", "under_investigation", "closed", "closed"]),
            "notes": random.choice(["", "Mutual aid requested", "Building evacuated", "Traffic diverted", "Report filed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fire Inspection")
    def generate_fire_inspection(self, department=None, station=None, inspector=None, building_type=None, inspection_date=None, status=None, overrides=None):
        """Generates a fire-safety inspection with violations, score, result and re-inspection date.

        Arguments:
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``building_type`` (default ``None``): Optional building type override; a realistic value is chosen when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_number``, ``department_id``, ``station_id``, ``inspector_id``, ``inspector_name``, ``building_name``, ``building_type``, ``address``, ``city``, ``date``, ``inspection_type``, ``violations_count``, ``violations``, ``score``, ``result``, ``corrective_deadline``, ``reinspection_required``, ``certificate_issued``, ``fee``, ``department``, ``station``, ``inspector``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Inspection |
        """
        department = department or self.generate_fire_department()
        station = station or self.generate_fire_station(department=department)
        inspector = inspector or self.generate_firefighter(department=department, station=station)
        building_type = building_type or random.choice(self.BUILDING_TYPES)
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        violations = random.randint(0, 9)
        score = max(0, 100 - violations * random.randint(4, 10))
        record = {
            "inspection_id": f"fdq_{secrets.token_hex(4)}",
            "inspection_number": f"FIRE-INSP-{random.randint(100000, 999999)}",
            "department_id": department.get("department_id"),
            "station_id": station.get("station_id"),
            "inspector_id": inspector.get("firefighter_id"),
            "inspector_name": inspector.get("name"),
            "building_name": random.choice(["Al Noor Mall", "City Hospital", "Green Tower", "Industrial Warehouse", "Sunrise Hotel", "Al Rawda School", "Central Restaurant"]),
            "building_type": building_type,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Main Street'])}, {station.get('district')}",
            "city": department.get("city"),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Annual", "Follow-up", "Complaint", "Pre-opening", "License Renewal", "Random"]),
            "violations_count": violations,
            "violations": random.sample(["Blocked exit", "Expired extinguisher", "Missing signage", "Faulty alarm", "Overloaded electrical", "Storage hazard", "Sprinkler obstruction", "Emergency lighting"], k=min(violations, 8)),
            "score": score,
            "result": "pass" if score >= 85 else ("conditional" if score >= 65 else "fail"),
            "corrective_deadline": (day + timedelta(days=random.choice([7, 14, 30]))).isoformat(),
            "reinspection_required": score < 85,
            "certificate_issued": score >= 85,
            "fee": round(random.uniform(150, 950), 2),
            "department": department,
            "station": station,
            "inspector": inspector,
            "currency": department.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "passed", "failed", "reinspection_due"]),
            "notes": random.choice(["", "Owner briefed", "Corrective actions pending", "Certificate issued", "Follow-up scheduled"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fire Training")
    def generate_fire_training(self, department=None, station=None, instructor=None, topic=None, start_date=None, hours=None, attendees=None, status=None, overrides=None):
        """Generates a training session with topic, hours, attendees, pass rate and costs.

        Arguments:
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``topic`` (default ``None``): Optional topic value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``training_id``, ``training_code``, ``department_id``, ``station_id``, ``instructor_id``, ``instructor_name``, ``topic``, ``date``, ``start_time``, ``duration_hours``, ``location``, ``attendees``, ``passed``, ``failed``, ``pass_rate_percent``, ``certification_issued``, ``cost_per_person``, ``total_cost``, ``requires_practical``, ``equipment_used``, ``department``, ``station``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Training |
        """
        department = department or self.generate_fire_department()
        station = station or self.generate_fire_station(department=department)
        instructor = instructor or self.generate_firefighter(department=department, station=station, rank="Captain")
        topic = topic or random.choice(["Live Fire Drill", "Hazmat Response", "Rope Rescue", "CPR Refresher", "SCBA Confidence", "Fire Investigation", "Pump Operations", "Wildland Fire", "Building Evacuation"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = float(hours) if hours is not None else random.choice([2, 4, 6, 8])
        count = int(attendees) if attendees is not None else random.randint(6, 60)
        passed = random.randint(max(0, count - max(1, count // 8)), count)
        cost_per_person = round(random.uniform(50, 350), 2)
        record = {
            "training_id": f"fdtr_{secrets.token_hex(4)}",
            "training_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "department_id": department.get("department_id"),
            "station_id": station.get("station_id"),
            "instructor_id": instructor.get("firefighter_id"),
            "instructor_name": instructor.get("name"),
            "topic": topic,
            "date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "13:00", "16:00", "19:00"]),
            "duration_hours": duration,
            "location": random.choice(["Training Center", "Station Yard", "Burn Building", "Virtual Room", "On-site Facility"]),
            "attendees": count,
            "passed": passed,
            "failed": count - passed,
            "pass_rate_percent": round(passed / max(1, count) * 100.0, 1),
            "certification_issued": topic in ("CPR Refresher", "Hazmat Response", "Rope Rescue") and passed > 0,
            "cost_per_person": cost_per_person,
            "total_cost": round(count * cost_per_person, 2),
            "requires_practical": topic not in ("Fire Investigation",),
            "equipment_used": random.sample(["SCBA", "Hoses", "Ladders", "Extinguishers", "Rescue Mannequin", "Hazmat Suits", "Thermal Camera"], k=random.randint(2, 5)),
            "department": department,
            "station": station,
            "instructor": instructor,
            "currency": department.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "in_progress", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Practical assessment included", "Mandatory attendance", "Annual refresher", "External instructor"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fire Permit")
    def generate_fire_permit(self, department=None, permit_type=None, issue_date=None, status=None, overrides=None):
        """Generates a fire-safety permit with type, authority, fees, VAT and validity dates.

        Arguments:
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``permit_type`` (default ``None``): Optional permit type override.
        - ``issue_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``department_id``, ``permit_type``, ``applicant_name``, ``organization``, ``site_address``, ``issue_date``, ``expiry_date``, ``duration_days``, ``permit_fee``, ``vat_amount``, ``total``, ``inspection_required``, ``inspection_passed``, ``conditions``, ``department``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Permit |
        """
        department = department or self.generate_fire_department()
        permit_type = permit_type or random.choice(["Fire Safety Certificate", "Hot Work Permit", "Occupancy Permit", "Event Fire Safety Permit", "LPG Storage Permit", "Fireworks Permit", "Temporary Structure Permit"])
        day = date.fromisoformat(str(issue_date)) if issue_date else self._date_from_days(0)
        duration = random.choice([7, 30, 90, 365, 730])
        fee = round(random.uniform(100, 2500), 2)
        vat = round(fee * 0.15, 2)
        record = {
            "permit_id": f"fdpm_{secrets.token_hex(4)}",
            "permit_number": f"FPM-{random.randint(100000, 999999)}",
            "department_id": department.get("department_id"),
            "permit_type": permit_type,
            "applicant_name": self._person(),
            "organization": random.choice(["Al Noor Events", "Gulf Construction", "City Mall", "Desert Towers", "Sunrise Hotel", "Red Sea Factory", "Green Energy"]),
            "site_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Corniche Road', 'Industrial Road'])}, {department.get('city')}",
            "issue_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "permit_fee": fee,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "inspection_required": permit_type in ("Fire Safety Certificate", "Occupancy Permit", "LPG Storage Permit"),
            "inspection_passed": random.choice([True, True, False]),
            "conditions": random.sample(["Fire watch required", "Extinguishers on site", "Clear exit routes", "No open flame", "Emergency plan approved", "Sprinkler coverage verified"], k=random.randint(2, 4)),
            "department": department,
            "currency": department.get("currency", "SAR"),
            "status": status or random.choice(["applied", "under_review", "approved", "active", "expired", "suspended", "rejected"]),
            "notes": random.choice(["", "Copy sent to applicant", "Inspection booked", "Renewal reminder set", "Conditions attached"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fire Hydrant")
    def generate_fire_hydrant(self, department=None, station=None, flow_rate_gpm=None, status=None, overrides=None):
        """Generates a fire hydrant with location, type, flow, pressure, inspection and status.

        Arguments:
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``flow_rate_gpm`` (default ``None``): Optional flow rate gpm value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``hydrant_id``, ``hydrant_code``, ``department_id``, ``station_id``, ``station_name``, ``location``, ``city``, ``district``, ``hydrant_type``, ``diameter_mm``, ``outlets``, ``flow_rate_gpm``, ``static_pressure_psi``, ``residual_pressure_psi``, ``last_inspection_date``, ``next_inspection_date``, ``condition``, ``painted``, ``obstructed``, ``access_locked``, ``department``, ``station``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Hydrant |
        """
        department = department or self.generate_fire_department()
        station = station or self.generate_fire_station(department=department)
        flow = float(flow_rate_gpm) if flow_rate_gpm is not None else random.choice([500, 750, 1000, 1250, 1500, 2000, 2500])
        last_inspected = self._now().date() - timedelta(days=random.randint(1, 365))
        record = {
            "hydrant_id": f"fdh_{secrets.token_hex(4)}",
            "hydrant_code": f"HYD-{random.randint(1000, 9999)}",
            "department_id": department.get("department_id"),
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "location": f"{random.choice(['King Fahd Road', 'Olaya Street', 'District Road', 'Main Street'])}, {station.get('district')}",
            "city": department.get("city"),
            "district": station.get("district"),
            "hydrant_type": random.choice(["Dry Barrel", "Wet Barrel", "Pillar", "Flush", "Monitor", "Underground"]),
            "diameter_mm": random.choice([80, 100, 150, 200, 250]),
            "outlets": random.choice([1, 2, 2, 3]),
            "flow_rate_gpm": flow,
            "static_pressure_psi": random.randint(35, 120),
            "residual_pressure_psi": random.randint(20, 85),
            "last_inspection_date": last_inspected.isoformat(),
            "next_inspection_date": (last_inspected + timedelta(days=random.choice([180, 365]))).isoformat(),
            "condition": random.choice(["Good", "Good", "Good", "Fair", "Needs repair", "Out of service"]),
            "painted": random.choice([True, True, False]),
            "obstructed": random.choice([False, False, False, True]),
            "access_locked": random.choice([False, False, True]),
            "department": department,
            "station": station,
            "status": status or random.choice(["operational", "operational", "operational", "inspection_due", "maintenance", "out_of_service"]),
            "notes": random.choice(["", "Visible from road", "Tested recently", "Needs valve repair", "New installation"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Fire Department Invoice")
    def generate_fire_department_invoice(self, department=None, permit=None, inspection=None, training=None, event_standby_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled fire-department invoice from permits, inspections, training and standby fees.

        Arguments:
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``permit`` (default ``None``): Optional permit value; the default or a generated value is used when omitted.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``training`` (default ``None``): Optional training value; the default or a generated value is used when omitted.
        - ``event_standby_fee`` (default ``None``): Optional event standby fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``department_id``, ``department_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``department``, ``permit``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Department Invoice |
        """
        department = department or self.generate_fire_department()
        items = []
        if permit:
            items.append({"description": f"{permit.get('permit_type', 'Fire permit')}", "quantity": 1, "unit_price": float(permit.get("permit_fee", 0.0))})
        if inspection:
            items.append({"description": f"Fire inspection ({inspection.get('building_type', 'building')})", "quantity": 1, "unit_price": float(inspection.get("fee", 0.0))})
        if training:
            items.append({"description": f"{training.get('topic', 'Fire training')} x {training.get('attendees', 1)}", "quantity": 1, "unit_price": float(training.get("total_cost", 0.0))})
        if event_standby_fee is not None:
            items.append({"description": "Event fire standby crew", "quantity": 1, "unit_price": float(event_standby_fee)})
        if not items:
            items.append({"description": "Fire safety permit", "quantity": 1, "unit_price": 500.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"fdi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-FD-{random.randint(100000, 999999)}",
            "department_id": department.get("department_id"),
            "department_name": department.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": department.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=14)).isoformat(),
            "payment_method": random.choice(["Card", "Bank Transfer", "Cash", "Government Account"]),
            "department": department,
            "permit": permit,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Municipal service", "Permit included", "Training invoice"]),
        }
        return self._merge_overrides(record, overrides)
