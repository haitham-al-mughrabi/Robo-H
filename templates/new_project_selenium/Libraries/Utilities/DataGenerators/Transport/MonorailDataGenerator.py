import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MonorailDataGenerator:
    """
    Robot Framework library for monorail test data: systems, lines, stations,
    trains, drivers, trips, tickets, maintenance, safety inspections and invoices.

    Generators are dynamic, derive travel times, capacities and totals from
    parent records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${system}= | Generate Monorail System | city=Riyadh |
    | ${line}= | Generate Monorail Line | stations=8 |
    | ${ticket}= | Generate Monorail Ticket | quantity=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    LINE_TYPES = ["Airport Line", "City Center Line", "Suburban Line", "Tourist Loop", "Campus Line", "Exhibition Line", "Coastal Line", "Ring Line"]
    TRAIN_TYPES = ["Light Monorail", "Heavy Monorail", "Airport Shuttle", "Tourist Train", "Maglev", "Automated People Mover", "Express Train"]
    TICKET_TYPES = ["Single Ride", "Return Ticket", "Day Pass", "Family Pass", "Monthly Pass", "Airport Express", "Tourist Pass", "Group Ticket"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "AlUla", "Tabuk", "Khobar", "Abha"]
    DISTRICTS = ["Downtown", "Airport District", "Corniche", "Al Olaya", "Al Malqa", "University District", "Old Town", "Exhibition City"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SYSTEM_NAMES = ["SkyRail Monorail", "City Glide", "Desert Monorail", "MetroLink", "Airport SkyTrain", "Green Line Monorail", "Future Rail", "Harbor Monorail"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(MonorailDataGenerator.FIRST_NAMES)} {random.choice(MonorailDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Monorail Line Types")
    def get_monorail_line_types(self):
        """Returns supported monorail line types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Monorail Line Types |
        """
        return list(self.LINE_TYPES)

    @keyword("Get Monorail Train Types")
    def get_monorail_train_types(self):
        """Returns supported monorail train types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Monorail Train Types |
        """
        return list(self.TRAIN_TYPES)

    @keyword("Generate Monorail System")
    def generate_monorail_system(self, name=None, city=None, status=None, overrides=None):
        """Generates a monorail system with lines, stations, trains, capacity and ticket pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``system_id``, ``system_code``, ``name``, ``operator_name``, ``general_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``line_types``, ``lines_count``, ``stations_count``, ``network_length_km``, ``trains_count``, ``train_types``, ``cars_per_train``, ``seats_per_car``, ``max_speed_kmh``, ``average_speed_kmh``, ``headway_minutes``, ``capacity_per_hour``, ``operating_hours``, ``automated``, ``driverless``, ``airport_connection``, ``parking_spaces``, ``ticket_price``, ``day_pass_price``, ``monthly_pass_price``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Monorail System |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SYSTEM_NAMES)} {city}"
        lines = random.randint(1, 6)
        stations = random.randint(lines * 3, lines * 12)
        record = {
            "system_id": f"mrs_{secrets.token_hex(4)}",
            "system_code": f"MRS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "operator_name": self._person(),
            "general_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Airport Road', 'Railway Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@monorail.example.sa",
            "website": f"https://www.monorail_{secrets.token_hex(2)}.example.sa",
            "line_types": random.sample(self.LINE_TYPES, k=min(lines, len(self.LINE_TYPES))),
            "lines_count": lines,
            "stations_count": stations,
            "network_length_km": round(random.uniform(5.0, 120.0), 1),
            "trains_count": random.randint(lines * 3, lines * 15),
            "train_types": random.sample(self.TRAIN_TYPES, k=random.randint(2, 5)),
            "cars_per_train": random.choice([2, 3, 4, 6, 8]),
            "seats_per_car": random.choice([40, 48, 56, 64, 72]),
            "max_speed_kmh": round(random.uniform(50, 100), 1),
            "average_speed_kmh": round(random.uniform(28, 55), 1),
            "headway_minutes": random.choice([2, 3, 4, 5, 6, 8, 10]),
            "capacity_per_hour": random.randint(2000, 30000),
            "operating_hours": random.choice(["05:00-01:00", "06:00-00:00", "24 hours", "05:30-23:30"]),
            "automated": random.choice([True, True, False]),
            "driverless": random.choice([True, False]),
            "airport_connection": random.choice([True, False]),
            "parking_spaces": random.randint(50, 2000),
            "ticket_price": round(random.uniform(4, 25), 2),
            "day_pass_price": round(random.uniform(15, 60), 2),
            "monthly_pass_price": round(random.uniform(120, 450), 2),
            "staff_count": random.randint(30, 800),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(20, 2500),
            "currency": "SAR",
            "status": status or random.choice(["operational", "operational", "operational", "busy", "partial_service", "maintenance", "closed"]),
            "notes": random.choice(["", "Automated operation", "Airport express available", "Night service", "Wi-Fi on trains"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Monorail Line")
    def generate_monorail_line(self, system=None, line_type=None, stations=None, length_km=None, status=None, overrides=None):
        """Generates a monorail line with stations, length, travel time and headway.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``line_type`` (default ``None``): Optional line type override; a realistic value is chosen when omitted.
        - ``stations`` (default ``None``): Optional stations value; the default or a generated value is used when omitted.
        - ``length_km`` (default ``None``): Optional length km value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``line_id``, ``line_code``, ``system_id``, ``system_name``, ``line_name``, ``line_type``, ``start_station``, ``end_station``, ``stations_count``, ``length_km``, ``average_speed_kmh``, ``travel_time_minutes``, ``headway_minutes``, ``trains_assigned``, ``daily_passengers``, ``operating_start``, ``operating_end``, ``elevated``, ``accessible``, ``system``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Monorail Line |
        """
        system = system or self.generate_monorail_system()
        line_type = line_type or random.choice(system.get("line_types", self.LINE_TYPES))
        station_count = int(stations) if stations is not None else random.randint(4, 22)
        length = float(length_km) if length_km is not None else round(random.uniform(3, 45), 1)
        avg_speed = float(system.get("average_speed_kmh", 40.0) or 40.0)
        travel = max(3, round(length / max(1.0, avg_speed) * 60.0 + station_count * 0.6, 1))
        record = {
            "line_id": f"mrl_{secrets.token_hex(4)}",
            "line_code": f"LINE-{random.choice('ABCDEFGH')}-{random.randint(10, 99)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "line_name": f"{line_type} {random.choice(['North', 'South', 'East', 'West', 'Central'])}",
            "line_type": line_type,
            "start_station": f"Station {random.randint(1, 20)}",
            "end_station": f"Station {random.randint(21, 60)}",
            "stations_count": station_count,
            "length_km": length,
            "average_speed_kmh": avg_speed,
            "travel_time_minutes": travel,
            "headway_minutes": int(system.get("headway_minutes", 5) or 5),
            "trains_assigned": random.randint(2, int(system.get("trains_count", 20) or 20)),
            "daily_passengers": random.randint(1000, 85000),
            "operating_start": random.choice(["05:00", "05:30", "06:00", "06:30"]),
            "operating_end": random.choice(["22:00", "23:00", "23:30", "00:30", "01:00"]),
            "elevated": random.choice([True, True, False]),
            "accessible": random.choice([True, True, False]),
            "system": system,
            "status": status or random.choice(["operational", "operational", "operational", "busy", "partial_service", "suspended", "construction"]),
            "notes": random.choice(["", "Airport route", "City center loop", "Peak demand high", "Planned extension"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Monorail Station")
    def generate_monorail_station(self, system=None, station_name=None, platforms=None, status=None, overrides=None):
        """Generates a monorail station with platforms, amenities, passenger flow and status.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``station_name`` (default ``None``): Optional station name override; a realistic value is chosen when omitted.
        - ``platforms`` (default ``None``): Optional platforms value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``station_id``, ``station_code``, ``system_id``, ``system_name``, ``station_name``, ``city``, ``district``, ``address``, ``station_type``, ``platforms``, ``tracks``, ``boarding_gates``, ``elevation_m``, ``ticket_office``, ``ticket_machines``, ``fare_gates``, ``elevators``, ``escalators``, ``accessible``, ``restrooms``, ``retail_shops``, ``cafe``, ``parking_spaces``, ``bus_connection``, ``daily_passengers``, ``staff_count``, ``system``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Monorail Station |
        """
        system = system or self.generate_monorail_system()
        station_name = station_name or f"{random.choice(['Central', 'Corniche', 'Airport', 'University', 'Mall', 'Business', 'Old Town', 'Exhibition'])} Station"
        platforms = int(platforms) if platforms is not None else random.choice([2, 4, 6])
        record = {
            "station_id": f"mrst_{secrets.token_hex(4)}",
            "station_code": f"ST-{random.randint(100, 999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "station_name": station_name,
            "city": system.get("city"),
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Airport Road', 'Main Street'])}, {system.get('city')}",
            "station_type": random.choice(["Terminal", "Interchange", "Intermediate", "Airport", "Underground", "Elevated"]),
            "platforms": platforms,
            "tracks": platforms * 2,
            "boarding_gates": platforms * random.randint(2, 6),
            "elevation_m": round(random.uniform(-15, 25), 1),
            "ticket_office": random.choice([True, True, False]),
            "ticket_machines": random.randint(2, 16),
            "fare_gates": random.randint(2, 20),
            "elevators": random.randint(0, 6),
            "escalators": random.randint(0, 10),
            "accessible": random.choice([True, True, False]),
            "restrooms": random.choice([True, True, False]),
            "retail_shops": random.randint(0, 12),
            "cafe": random.choice([True, False]),
            "parking_spaces": random.randint(0, 600),
            "bus_connection": random.choice([True, True, False]),
            "daily_passengers": random.randint(1500, 75000),
            "staff_count": random.randint(4, 40),
            "system": system,
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed", "construction"]),
            "notes": random.choice(["", "Accessible elevators", "Interchange station", "Airport terminal link", "Smart gates"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Monorail Train")
    def generate_monorail_train(self, system=None, line=None, train_type=None, cars=None, year=None, status=None, overrides=None):
        """Generates a monorail train with cars, capacity, mileage, maintenance and status.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``line`` (default ``None``): Optional line value; the default or a generated value is used when omitted.
        - ``train_type`` (default ``None``): Optional train type override; a realistic value is chosen when omitted.
        - ``cars`` (default ``None``): Optional cars value; the default or a generated value is used when omitted.
        - ``year`` (default ``None``): Optional vehicle model year.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``train_id``, ``train_number``, ``system_id``, ``line_id``, ``line_name``, ``line_code``, ``train_type``, ``cars``, ``seats_per_car``, ``seats_total``, ``standing_capacity``, ``max_capacity``, ``manufacturer``, ``model``, ``year``, ``age_years``, ``max_speed_kmh``, ``mileage_km``, ``operating_hours``, ``last_service_date``, ``next_service_date``, ``automated``, ``air_conditioning``, ``wifi``, ``cctv_cameras``, ``system``, ``line``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Monorail Train |
        """
        system = system or self.generate_monorail_system()
        line = line or self.generate_monorail_line(system=system)
        train_type = train_type or random.choice(system.get("train_types", self.TRAIN_TYPES))
        car_count = int(cars) if cars is not None else int(system.get("cars_per_train", 4) or 4)
        seats_per_car = int(system.get("seats_per_car", 56) or 56)
        built = int(year) if year is not None else random.randint(2012, 2026)
        last_service = self._now().date() - timedelta(days=random.randint(5, 120))
        record = {
            "train_id": f"mrt_{secrets.token_hex(4)}",
            "train_number": f"TRN-{random.randint(10, 999):03d}",
            "system_id": system.get("system_id"),
            "line_id": line.get("line_id"),
            "line_name": line.get("line_name"),
            "line_code": line.get("line_code"),
            "train_type": train_type,
            "cars": car_count,
            "seats_per_car": seats_per_car,
            "seats_total": car_count * seats_per_car,
            "standing_capacity": 0,
            "max_capacity": 0,
            "manufacturer": random.choice(["Alstom", "Bombardier", "Hitachi", "CRRC", "Siemens", "Mitsubishi", "BYD SkyRail"]),
            "model": f"{train_type[:3].upper()}-{random.randint(100, 999)}",
            "year": built,
            "age_years": max(0, self._now().year - built),
            "max_speed_kmh": float(system.get("max_speed_kmh", 80.0)),
            "mileage_km": random.randint(1000, 650000),
            "operating_hours": random.randint(100, 30000),
            "last_service_date": last_service.isoformat(),
            "next_service_date": (last_service + timedelta(days=random.choice([30, 60, 90]))).isoformat(),
            "automated": bool(system.get("automated", True)),
            "air_conditioning": True,
            "wifi": random.choice([True, True, False]),
            "cctv_cameras": random.randint(2, 20),
            "system": system,
            "line": line,
            "status": status or random.choice(["in_service", "in_service", "in_service", "in_service", "standby", "maintenance", "out_of_service"]),
            "notes": random.choice(["", "Recently serviced", "New interior", "Reserve train", "Priority service unit"]),
        }
        record["standing_capacity"] = car_count * random.randint(12, 24)
        record["max_capacity"] = record["seats_total"] + record["standing_capacity"]
        return self._merge_overrides(record, overrides)

    @keyword("Generate Monorail Driver")
    def generate_monorail_driver(self, system=None, name=None, license_class=None, shift=None, status=None, overrides=None):
        """Generates a monorail driver/operator with license, certifications, shift and experience.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``license_class`` (default ``None``): Optional license class value; the default or a generated value is used when omitted.
        - ``shift`` (default ``None``): Optional shift value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``driver_id``, ``employee_number``, ``system_id``, ``system_name``, ``name``, ``phone``, ``email``, ``license_class``, ``license_number``, ``license_expiry``, ``shift``, ``certifications``, ``experience_years``, ``trips_operated``, ``languages``, ``rating``, ``system``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Monorail Driver |
        """
        system = system or self.generate_monorail_system()
        name = name or self._person()
        record = {
            "driver_id": f"mrd_{secrets.token_hex(4)}",
            "employee_number": f"OP-{random.randint(10000, 99999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@monorail.example.sa",
            "license_class": license_class or random.choice(["Monorail Operator", "Automated Train Operator", "Senior Operator", "Trainer", "Rescue Operator"]),
            "license_number": f"RL-{random.randint(100000, 999999)}",
            "license_expiry": self._date_from_days(random.randint(30, 700)).isoformat(),
            "shift": shift or random.choice(["Morning", "Evening", "Night", "Rotating", "On-call"]),
            "certifications": random.sample(["Rail Safety", "Emergency Evacuation", "First Aid", "Fire Safety", "Passenger Service", "Electrical Awareness"], k=random.randint(1, 3)),
            "experience_years": random.randint(1, 25),
            "trips_operated": random.randint(100, 15000),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "system": system,
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Trainer certified", "Night shift", "Emergency response team", "Bilingual"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Monorail Trip")
    def generate_monorail_trip(self, system=None, line=None, train=None, driver=None, trip_date=None, departure_time=None, passengers=None, status=None, overrides=None):
        """Generates a monorail trip with schedule, arrival time, passenger load and occupancy.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``line`` (default ``None``): Optional line value; the default or a generated value is used when omitted.
        - ``train`` (default ``None``): Optional train value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``trip_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``departure_time`` (default ``None``): Optional time override (``HH:MM``); derived when omitted.
        - ``passengers`` (default ``None``): Optional passengers value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``trip_id``, ``trip_code``, ``system_id``, ``system_name``, ``line_id``, ``line_name``, ``train_id``, ``train_number``, ``driver_id``, ``driver_name``, ``date``, ``departure_at``, ``arrival_at``, ``duration_minutes``, ``direction``, ``passengers``, ``max_capacity``, ``occupancy_percent``, ``peak_trip``, ``on_time``, ``delay_minutes``, ``platform``, ``system``, ``line``, ``train``, ``driver``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Monorail Trip |
        """
        system = system or self.generate_monorail_system()
        line = line or self.generate_monorail_line(system=system)
        train = train or self.generate_monorail_train(system=system, line=line)
        driver = driver or self.generate_monorail_driver(system=system)
        day = date.fromisoformat(str(trip_date)) if trip_date else self._date_from_days(0)
        departure_time = departure_time or random.choice(["05:30", "07:00", "08:30", "10:00", "12:00", "15:30", "17:00", "18:30", "20:00", "22:00"])
        hour, minute = (int(x) for x in str(departure_time).split(":")[:2])
        departs = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = float(line.get("travel_time_minutes", 25.0) or 25.0)
        max_cap = int(train.get("max_capacity", 200) or 200)
        count = int(passengers) if passengers is not None else random.randint(10, max_cap)
        record = {
            "trip_id": f"mrtp_{secrets.token_hex(4)}",
            "trip_code": f"TRIP-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "line_id": line.get("line_id"),
            "line_name": line.get("line_name"),
            "train_id": train.get("train_id"),
            "train_number": train.get("train_number"),
            "driver_id": driver.get("driver_id"),
            "driver_name": driver.get("name"),
            "date": day.isoformat(),
            "departure_at": self._iso(departs),
            "arrival_at": self._iso(departs + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "direction": random.choice(["Outbound", "Inbound"]),
            "passengers": count,
            "max_capacity": max_cap,
            "occupancy_percent": round(count / max(1, max_cap) * 100.0, 1),
            "peak_trip": hour in (7, 8, 15, 16, 17, 18),
            "on_time": random.choice([True, True, True, False]),
            "delay_minutes": 0.0,
            "platform": random.choice(["Platform 1", "Platform 2", "Platform 3", "Platform 4"]),
            "system": system,
            "line": line,
            "train": train,
            "driver": driver,
            "status": status or random.choice(["scheduled", "boarding", "in_transit", "completed", "completed", "completed", "delayed", "cancelled"]),
            "notes": random.choice(["", "Smooth trip", "Busy service", "Minor delay", "Automated operation"]),
        }
        if not record["on_time"]:
            record["delay_minutes"] = round(random.uniform(1.0, 12.0), 1)
        return self._merge_overrides(record, overrides)

    @keyword("Generate Monorail Ticket")
    def generate_monorail_ticket(self, system=None, ticket_type=None, quantity=None, travel_date=None, status=None, overrides=None):
        """Generates a monorail ticket order with type, quantity, fees, VAT and total.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``ticket_type`` (default ``None``): Optional ticket type override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``travel_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``system_id``, ``system_name``, ``ticket_type``, ``quantity``, ``travel_date``, ``valid_until``, ``unit_price``, ``subtotal``, ``booking_fee``, ``vat_amount``, ``total``, ``currency``, ``qr_code``, ``channel``, ``system``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Monorail Ticket |
        """
        system = system or self.generate_monorail_system()
        ticket_type = ticket_type or random.choice(self.TICKET_TYPES)
        qty = int(quantity) if quantity is not None else random.randint(1, 6)
        day = date.fromisoformat(str(travel_date)) if travel_date else self._date_from_days(0)
        base = float(system.get("ticket_price", 10.0))
        unit = {
            "Single Ride": base,
            "Return Ticket": round(base * 1.8, 2),
            "Day Pass": float(system.get("day_pass_price", 30.0)),
            "Family Pass": round(float(system.get("day_pass_price", 30.0)) * 2.6, 2),
            "Monthly Pass": float(system.get("monthly_pass_price", 250.0)),
            "Airport Express": round(base * 2.4, 2),
            "Tourist Pass": round(float(system.get("day_pass_price", 30.0)) * 1.5, 2),
            "Group Ticket": round(base * 0.8, 2),
        }.get(ticket_type, base)
        subtotal = round(unit * qty, 2)
        fee = round(subtotal * 0.02, 2)
        vat = round((subtotal + fee) * 0.15, 2)
        record = {
            "ticket_id": f"mrtk_{secrets.token_hex(4)}",
            "ticket_number": f"MRT-{random.randint(10000000, 99999999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "ticket_type": ticket_type,
            "quantity": qty,
            "travel_date": day.isoformat(),
            "valid_until": (day + timedelta(days=30 if ticket_type == "Monthly Pass" else 1)).isoformat(),
            "unit_price": unit,
            "subtotal": subtotal,
            "booking_fee": fee,
            "vat_amount": vat,
            "total": round(subtotal + fee + vat, 2),
            "currency": system.get("currency", "SAR"),
            "qr_code": f"MRS-{secrets.token_hex(6).upper()}",
            "channel": random.choice(["Ticket Office", "Ticket Machine", "Mobile App", "Website", "Agent", "Corporate"]),
            "system": system,
            "status": status or random.choice(["confirmed", "confirmed", "active", "used", "expired", "cancelled", "refunded"]),
            "notes": random.choice(["", "Scan at fare gate", "Non-refundable after use", "Includes airport express", "Family travel"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Monorail Maintenance")
    def generate_monorail_maintenance(self, system=None, train=None, maintenance_type=None, start_date=None, hours=None, status=None, overrides=None):
        """Generates train maintenance with type, downtime, labor, parts, cost and next due date.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``train`` (default ``None``): Optional train value; the default or a generated value is used when omitted.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``work_order``, ``system_id``, ``system_name``, ``train_id``, ``train_number``, ``maintenance_type``, ``date``, ``technician_name``, ``downtime_hours``, ``labor_rate``, ``labor_cost``, ``parts_cost``, ``total_cost``, ``parts_replaced``, ``next_service_date``, ``train_available``, ``system``, ``train``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Monorail Maintenance |
        """
        system = system or self.generate_monorail_system()
        train = train or self.generate_monorail_train(system=system)
        maintenance_type = maintenance_type or random.choice(["Brake inspection", "Door service", "Bogie check", "HVAC service", "Traction motor service", "Wheel alignment", "Battery check", "Annual overhaul", "Software update"])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = float(hours) if hours is not None else round(random.uniform(1.5, 16.0), 1)
        labor_rate = round(random.uniform(100, 320), 2)
        parts = round(random.uniform(0, 18000), 2)
        record = {
            "maintenance_id": f"mrm_{secrets.token_hex(4)}",
            "work_order": f"WO-MRS-{random.randint(100000, 999999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "train_id": train.get("train_id"),
            "train_number": train.get("train_number"),
            "maintenance_type": maintenance_type,
            "date": day.isoformat(),
            "technician_name": self._person(),
            "downtime_hours": duration,
            "labor_rate": labor_rate,
            "labor_cost": round(duration * labor_rate, 2),
            "parts_cost": parts,
            "total_cost": round(duration * labor_rate + parts, 2),
            "parts_replaced": random.sample(["Brake pads", "Door motor", "Wheel bearing", "Air filter", "Battery", "Sensor", "HVAC compressor", "Coupler"], k=random.randint(0, 4)),
            "next_service_date": (day + timedelta(days=random.choice([30, 60, 90, 180]))).isoformat(),
            "train_available": random.choice([True, True, False]),
            "system": system,
            "train": train,
            "currency": system.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "deferred", "on_hold"]),
            "notes": random.choice(["", "Overnight work", "Test run completed", "Spare parts ordered", "Vendor technician on site"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Monorail Safety Inspection")
    def generate_monorail_safety_inspection(self, system=None, train=None, inspection_date=None, status=None, overrides=None):
        """Generates a safety inspection with score, findings, result and next inspection date.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``train`` (default ``None``): Optional train value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``system_id``, ``system_name``, ``train_id``, ``train_number``, ``inspector_name``, ``authority``, ``date``, ``inspection_type``, ``findings_count``, ``findings``, ``score``, ``result``, ``corrective_actions``, ``certificate_number``, ``next_inspection_date``, ``system``, ``train``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Monorail Safety Inspection |
        """
        system = system or self.generate_monorail_system()
        train = train or self.generate_monorail_train(system=system)
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(None)
        findings = random.randint(0, 6)
        score = max(0, 100 - findings * random.randint(4, 9))
        record = {
            "inspection_id": f"mrq_{secrets.token_hex(4)}",
            "inspection_code": f"INSP-MRS-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "train_id": train.get("train_id"),
            "train_number": train.get("train_number"),
            "inspector_name": self._person(),
            "authority": random.choice(["Rail Safety Authority", "Ministry of Transport", "Civil Defense", "Internal Safety Team"]),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Annual", "Quarterly", "Post-maintenance", "Emergency", "Commissioning"]),
            "findings_count": findings,
            "findings": random.sample(["Brake response", "Door sensor", "Emergency phone", "Fire extinguisher", "Signage", "CCTV", "Emergency exit", "Wheel wear"], k=min(findings, 8)),
            "score": score,
            "result": "pass" if score >= 85 else ("conditional" if score >= 70 else "fail"),
            "corrective_actions": 0 if findings == 0 else random.randint(1, findings),
            "certificate_number": f"SAFE-MRS-{random.randint(100000, 999999)}" if score >= 70 else None,
            "next_inspection_date": (day + timedelta(days=random.choice([90, 180, 365]))).isoformat(),
            "system": system,
            "train": train,
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed", "overdue"]),
            "notes": random.choice(["", "All systems passed", "Minor corrective actions", "Re-inspection required", "Certificate issued"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Monorail Invoice")
    def generate_monorail_invoice(self, system=None, ticket=None, maintenance=None, group_booking_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled monorail invoice from tickets, maintenance and group fees.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``ticket`` (default ``None``): Optional ticket value; the default or a generated value is used when omitted.
        - ``maintenance`` (default ``None``): Optional maintenance value; the default or a generated value is used when omitted.
        - ``group_booking_fee`` (default ``None``): Optional group booking fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``system_id``, ``system_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``system``, ``ticket``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Monorail Invoice |
        """
        system = system or self.generate_monorail_system()
        items = []
        if ticket:
            items.append({"description": f"{ticket.get('ticket_type', 'Ticket')} x {ticket.get('quantity', 1)}", "quantity": 1, "unit_price": float(ticket.get("subtotal", 0.0))})
            if float(ticket.get("booking_fee", 0.0) or 0.0) > 0:
                items.append({"description": "Booking fee", "quantity": 1, "unit_price": float(ticket.get("booking_fee", 0.0))})
        if maintenance:
            items.append({"description": f"Maintenance: {maintenance.get('maintenance_type', '')}", "quantity": 1, "unit_price": float(maintenance.get("total_cost", 0.0))})
        if group_booking_fee is not None:
            items.append({"description": "Group booking service", "quantity": 1, "unit_price": float(group_booking_fee)})
        if not items:
            items.append({"description": "Monorail single ride", "quantity": 1, "unit_price": float(system.get("ticket_price", 10.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"mri_{secrets.token_hex(4)}",
            "invoice_number": f"INV-MRS-{random.randint(100000, 999999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": system.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Corporate Account", "Cash"]),
            "system": system,
            "ticket": ticket,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Corporate booking", "Maintenance recharge", "Monthly settlement"]),
        }
        return self._merge_overrides(record, overrides)
