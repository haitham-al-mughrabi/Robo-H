import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CableCarDataGenerator:
    """
    Robot Framework library for cable-car/ropeway test data: cable car systems,
    stations, cabins, rides, tickets, operators, maintenance, safety inspections,
    passes and invoices.

    Every generator is dynamic, derives related values from parent records and
    accepts optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${system}= | Generate Cable Car System | city=AlUla |
    | ${station}= | Generate Cable Car Station | elevation_m=1200 |
    | ${ride}= | Generate Cable Car Ride | passengers=6 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ROUTES = ["Mountain Cable Car", "City Gondola", "Coastal Cable Car", "Island Ropeway", "Historic Tramway", "Alpine Gondola", "Desert Ropeway", "Waterfront Cable Car"]
    CABIN_TYPES = ["Standard", "Panoramic", "VIP", "Open Chairlift", "Gondola", "Funicular", "Glass Floor", "Family Cabin"]
    MAINTENANCE_TYPES = ["Daily inspection", "Brake inspection", "Cable tension check", "Motor service", "Cabin refurbishment", "Emergency drill", "Annual certification", "Sensor calibration"]
    OPERATOR_LICENSES = ["Ropeway Operator", "Electrical Technician", "Mechanical Technician", "Rescue Operator", "Station Supervisor", "First Aid"]
    PASS_TYPES = ["Single Ride", "Return Ticket", "Day Pass", "Family Pass", "Annual Pass", "Tourist Pass", "Group Pass"]
    CITIES = ["AlUla", "Tabuk", "Abha", "Riyadh", "Jeddah", "Makkah", "Madinah", "Dammam", "Taif"]
    DISTRICTS = ["Old Town", "Mountain View", "Corniche", "Al Malqa", "Al Olaya", "Al Hamra", "Resort Area", "Downtown"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SYSTEM_NAMES = ["Sky Line Cable Car", "Mountain Gondola", "AlUla Skyway", "Coastal Ropeway", "Abha Cable Car", "Taif Gondola", "Red Sea Ropeway", "Green Mountain Lift"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CableCarDataGenerator.FIRST_NAMES)} {random.choice(CableCarDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Cable Car Routes")
    def get_cable_car_routes(self):
        """Returns supported cable car route types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cable Car Routes |
        """
        return list(self.ROUTES)

    @keyword("Get Cable Car Cabin Types")
    def get_cable_car_cabin_types(self):
        """Returns supported cable car cabin types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cable Car Cabin Types |
        """
        return list(self.CABIN_TYPES)

    @keyword("Get Cable Car Pass Types")
    def get_cable_car_pass_types(self):
        """Returns supported passenger pass types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cable Car Pass Types |
        """
        return list(self.PASS_TYPES)

    @keyword("Generate Cable Car System")
    def generate_cable_car_system(self, name=None, city=None, route=None, status=None, overrides=None):
        """Generates a cable car system with route, stations, cabins, capacity and ticket prices.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``system_id``, ``system_code``, ``name``, ``operator_name``, ``system_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``route_type``, ``line_length_km``, ``stations_count``, ``station_names``, ``cabins_count``, ``cabin_types``, ``max_speed_kmh``, ``ride_duration_minutes``, ``capacity_per_hour``, ``trip_distance_km``, ``ticket_price``, ``return_ticket_price``, ``vip_price``, ``family_pass_price``, ``operating_hours``, ``night_rides``, ``wheelchair_accessible``, ``parking_spaces``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cable Car System |
        """
        city = city or random.choice(self.CITIES)
        route = route or random.choice(self.ROUTES)
        name = name or f"{random.choice(self.SYSTEM_NAMES)} {city}"
        stations = random.randint(2, 8)
        record = {
            "system_id": f"ccs_{secrets.token_hex(4)}",
            "system_code": f"CCS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "operator_name": self._person(),
            "system_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"ride_{secrets.token_hex(3)}@cablecar.example.sa",
            "website": f"https://www.cablecar_{secrets.token_hex(2)}.example.sa",
            "route_type": route,
            "line_length_km": round(random.uniform(1.5, 12.0), 1),
            "stations_count": stations,
            "station_names": [f"Station {i + 1}" for i in range(stations)],
            "cabins_count": random.randint(8, 80),
            "cabin_types": random.sample(self.CABIN_TYPES, k=random.randint(2, 5)),
            "max_speed_kmh": round(random.uniform(18, 45), 1),
            "ride_duration_minutes": random.randint(6, 30),
            "capacity_per_hour": random.randint(300, 2500),
            "trip_distance_km": round(random.uniform(1.2, 10.0), 1),
            "ticket_price": round(random.uniform(25, 120), 2),
            "return_ticket_price": round(random.uniform(40, 180), 2),
            "vip_price": round(random.uniform(150, 450), 2),
            "family_pass_price": round(random.uniform(120, 350), 2),
            "operating_hours": random.choice(["09:00-22:00", "08:00-20:00", "10:00-23:00", "08:30-21:30"]),
            "night_rides": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "parking_spaces": random.randint(30, 300),
            "staff_count": random.randint(10, 80),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(20, 3000),
            "currency": "SAR",
            "status": status or random.choice(["operational", "operational", "operational", "busy", "maintenance", "weather_hold", "closed"]),
            "notes": random.choice(["", "Panoramic mountain views", "Night rides available", "VIP glass cabin", "Weather dependent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cable Car Station")
    def generate_cable_car_station(self, system=None, station_name=None, elevation_m=None, status=None, overrides=None):
        """Generates a cable car station with elevation, platforms, amenities and operating status.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``station_name`` (default ``None``): Optional station name override; a realistic value is chosen when omitted.
        - ``elevation_m`` (default ``None``): Optional elevation m value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``station_id``, ``station_code``, ``system_id``, ``system_name``, ``station_name``, ``station_type``, ``elevation_m``, ``platforms``, ``boarding_gates``, ``ticket_office``, ``vending_machines``, ``restrooms``, ``cafe``, ``gift_shop``, ``parking_spaces``, ``accessible``, ``waiting_area_seats``, ``staff_count``, ``opening_time``, ``closing_time``, ``system``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cable Car Station |
        """
        system = system or self.generate_cable_car_system()
        station_name = station_name or f"Station {random.randint(1, int(system.get('stations_count', 4) or 4))}"
        elevation = float(elevation_m) if elevation_m is not None else round(random.uniform(50, 2200), 1)
        record = {
            "station_id": f"cst_{secrets.token_hex(4)}",
            "station_code": f"ST-{random.randint(100, 999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "station_name": station_name,
            "station_type": random.choice(["Lower Terminal", "Upper Terminal", "Intermediate", "Valley Station", "Mountain Top", "City Station"]),
            "elevation_m": elevation,
            "platforms": random.randint(1, 4),
            "boarding_gates": random.randint(1, 12),
            "ticket_office": random.choice([True, True, False]),
            "vending_machines": random.choice([True, False]),
            "restrooms": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "gift_shop": random.choice([True, False]),
            "parking_spaces": random.randint(0, 200),
            "accessible": random.choice([True, True, False]),
            "waiting_area_seats": random.randint(10, 200),
            "staff_count": random.randint(2, 25),
            "opening_time": random.choice(["08:00", "08:30", "09:00", "10:00"]),
            "closing_time": random.choice(["20:00", "21:00", "22:00", "23:00"]),
            "system": system,
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed", "weather_hold"]),
            "notes": random.choice(["", "Main ticket office", "Great viewpoint", "Wheelchair accessible", "Souvenir shop"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cable Car Cabin")
    def generate_cable_car_cabin(self, system=None, cabin_code=None, cabin_type=None, capacity=None, status=None, overrides=None):
        """Generates a cable car cabin with type, capacity, specs, condition and inspection dates.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``cabin_code`` (default ``None``): Optional cabin code value; the default or a generated value is used when omitted.
        - ``cabin_type`` (default ``None``): Optional cabin type override; a realistic value is chosen when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``cabin_id``, ``cabin_code``, ``system_id``, ``system_name``, ``cabin_type``, ``capacity``, ``seats``, ``standing_places``, ``manufacturer``, ``model``, ``serial_number``, ``weight_kg``, ``max_speed_kmh``, ``glass_floor``, ``panoramic_windows``, ``air_conditioning``, ``music_system``, ``usb_charging``, ``wheelchair_friendly``, ``last_inspection_date``, ``next_inspection_date``, ``hours_operated``, ``system``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cable Car Cabin |
        """
        system = system or self.generate_cable_car_system()
        cabin_type = cabin_type or random.choice(self.CABIN_TYPES)
        cap = int(capacity) if capacity is not None else random.choice([4, 6, 8, 10, 16, 24, 40])
        cabin_code = cabin_code or f"CAB-{random.randint(1, 120):03d}"
        last_inspect = self._now().date() - timedelta(days=random.randint(1, 100))
        record = {
            "cabin_id": f"ccb_{secrets.token_hex(4)}",
            "cabin_code": cabin_code,
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "cabin_type": cabin_type,
            "capacity": cap,
            "seats": cap,
            "standing_places": max(0, cap - random.randint(cap // 2, cap)),
            "manufacturer": random.choice(["Doppelmayr", "Poma", "Leitner", "CWA", "Gangloff", "Sigma"]),
            "model": f"{cabin_type[:3].upper()}-{random.randint(100, 999)}",
            "serial_number": f"SN-{secrets.token_hex(4).upper()}",
            "weight_kg": random.randint(300, 3500),
            "max_speed_kmh": float(system.get("max_speed_kmh", 30.0)),
            "glass_floor": cabin_type == "Glass Floor",
            "panoramic_windows": cabin_type in ("Panoramic", "VIP", "Glass Floor"),
            "air_conditioning": random.choice([True, True, False]),
            "music_system": random.choice([True, False]),
            "usb_charging": random.choice([True, False]),
            "wheelchair_friendly": random.choice([True, True, False]),
            "last_inspection_date": last_inspect.isoformat(),
            "next_inspection_date": (last_inspect + timedelta(days=random.choice([30, 60, 90]))).isoformat(),
            "hours_operated": random.randint(50, 12000),
            "system": system,
            "status": status or random.choice(["active", "active", "active", "in_service", "maintenance", "out_of_service", "reserved"]),
            "notes": random.choice(["", "Panoramic cabin", "Recently refurbished", "VIP cabin", "Wheelchair ramp available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cable Car Ride")
    def generate_cable_car_ride(self, system=None, cabin=None, operator=None, start_station=None, end_station=None, trip_date=None, departure_time=None, passengers=None, status=None, overrides=None):
        """Generates a cable car ride with stations, departure/arrival, duration, passengers and operator.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``cabin`` (default ``None``): Optional cabin value; the default or a generated value is used when omitted.
        - ``operator`` (default ``None``): Optional operator value; the default or a generated value is used when omitted.
        - ``start_station`` (default ``None``): Optional start station value; the default or a generated value is used when omitted.
        - ``end_station`` (default ``None``): Optional end station value; the default or a generated value is used when omitted.
        - ``trip_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``departure_time`` (default ``None``): Optional time override (``HH:MM``); derived when omitted.
        - ``passengers`` (default ``None``): Optional passengers value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``ride_id``, ``ride_code``, ``system_id``, ``system_name``, ``cabin_id``, ``cabin_code``, ``cabin_type``, ``operator_name``, ``date``, ``departure_at``, ``arrival_at``, ``departure_station``, ``arrival_station``, ``duration_minutes``, ``distance_km``, ``passengers``, ``capacity``, ``seat_occupancy_percent``, ``ticket_type``, ``weather``, ``system``, ``cabin``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cable Car Ride |
        """
        system = system or self.generate_cable_car_system()
        cabin = cabin or self.generate_cable_car_cabin(system=system)
        day = date.fromisoformat(str(trip_date)) if trip_date else self._date_from_days(0)
        departure_time = departure_time or random.choice(["09:00", "10:00", "11:30", "13:00", "15:00", "17:30", "19:00", "20:30"])
        hour, minute = (int(x) for x in str(departure_time).split(":")[:2])
        departs = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = int(system.get("ride_duration_minutes", 15) or 15)
        stations = system.get("station_names", ["Station 1", "Station 2"])
        start_station = start_station or (stations[0] if stations else "Station 1")
        end_station = end_station or (stations[-1] if stations else "Station 2")
        count = int(passengers) if passengers is not None else random.randint(1, int(cabin.get("capacity", 8) or 8))
        record = {
            "ride_id": f"ccr_{secrets.token_hex(4)}",
            "ride_code": f"RIDE-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "cabin_id": cabin.get("cabin_id"),
            "cabin_code": cabin.get("cabin_code"),
            "cabin_type": cabin.get("cabin_type"),
            "operator_name": operator or self._person(),
            "date": day.isoformat(),
            "departure_at": self._iso(departs),
            "arrival_at": self._iso(departs + timedelta(minutes=duration)),
            "departure_station": start_station,
            "arrival_station": end_station,
            "duration_minutes": duration,
            "distance_km": float(system.get("trip_distance_km", 2.5)),
            "passengers": count,
            "capacity": int(cabin.get("capacity", 8) or 8),
            "seat_occupancy_percent": round(count / max(1, int(cabin.get("capacity", 8) or 8)) * 100.0, 1),
            "ticket_type": random.choice(self.PASS_TYPES),
            "weather": random.choice(["Clear", "Clear", "Cloudy", "Windy", "Rain", "Hot"]),
            "system": system,
            "cabin": cabin,
            "status": status or random.choice(["scheduled", "boarding", "in_transit", "completed", "completed", "cancelled", "weather_hold"]),
            "notes": random.choice(["", "Smooth ride", "Great views", "Cabin shared with group", "VIP cabin"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cable Car Ticket")
    def generate_cable_car_ticket(self, system=None, ticket_type=None, quantity=None, trip_date=None, start_station=None, end_station=None, status=None, overrides=None):
        """Generates a cable car ticket order with ticket type, quantity, fees, VAT and total.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``trip_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``start_station`` (default ``None``): Optional start station value; the default or a generated value is used when omitted.
        - ``end_station`` (default ``None``): Optional end station value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``system_id``, ``system_name``, ``ticket_type``, ``quantity``, ``trip_date``, ``start_station``, ``end_station``, ``unit_price``, ``subtotal``, ``booking_fee``, ``vat_amount``, ``total``, ``currency``, ``qr_code``, ``valid_until``, ``system``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cable Car Ticket |
        """
        system = system or self.generate_cable_car_system()
        ticket_type = ticket_type or random.choice(["Single Ride", "Return Ticket", "Day Pass", "Family Pass", "VIP", "Tourist Pass", "Group Pass"])
        qty = int(quantity) if quantity is not None else random.randint(1, 6)
        day = date.fromisoformat(str(trip_date)) if trip_date else self._date_from_days(0)
        stations = system.get("station_names", ["Station 1", "Station 2"])
        start_station = start_station or (stations[0] if stations else "Station 1")
        end_station = end_station or (stations[-1] if stations else "Station 2")
        single = float(system.get("ticket_price", 60.0))
        unit = {
            "Single Ride": single, "Return Ticket": float(system.get("return_ticket_price", 90.0)),
            "Day Pass": round(single * 1.6, 2), "Family Pass": float(system.get("family_pass_price", 200.0)),
            "VIP": float(system.get("vip_price", 250.0)), "Tourist Pass": round(single * 1.4, 2),
            "Group Pass": round(single * 0.75, 2),
        }.get(ticket_type, single)
        subtotal = round(unit * qty, 2)
        fee = round(subtotal * 0.02, 2)
        vat = round((subtotal + fee) * 0.15, 2)
        record = {
            "ticket_id": f"cct_{secrets.token_hex(4)}",
            "ticket_number": f"CCT-{random.randint(10000000, 99999999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "ticket_type": ticket_type,
            "quantity": qty,
            "trip_date": day.isoformat(),
            "start_station": start_station,
            "end_station": end_station,
            "unit_price": unit,
            "subtotal": subtotal,
            "booking_fee": fee,
            "vat_amount": vat,
            "total": round(subtotal + fee + vat, 2),
            "currency": system.get("currency", "SAR"),
            "qr_code": f"CC-{secrets.token_hex(6).upper()}",
            "valid_until": (day + timedelta(days=1)).isoformat() if ticket_type in ("Day Pass", "Tourist Pass") else day.isoformat(),
            "system": system,
            "status": status or random.choice(["confirmed", "confirmed", "pending", "used", "cancelled", "refunded"]),
            "notes": random.choice(["", "Arrive 15 minutes early", "Ticket valid all day", "VIP lounge access", "Weather dependent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cable Car Operator")
    def generate_cable_car_operator(self, system=None, name=None, shift=None, license_type=None, status=None, overrides=None):
        """Generates a cable car operator/staff profile with license, shift and experience.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``shift`` (default ``None``): Optional shift value; the default or a generated value is used when omitted.
        - ``license_type`` (default ``None``): Optional license type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``operator_id``, ``operator_code``, ``system_id``, ``system_name``, ``name``, ``email``, ``phone``, ``license_type``, ``license_number``, ``license_expiry``, ``certifications``, ``shift``, ``station``, ``experience_years``, ``languages``, ``system``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cable Car Operator |
        """
        system = system or self.generate_cable_car_system()
        name = name or self._person()
        license_type = license_type or random.choice(self.OPERATOR_LICENSES)
        record = {
            "operator_id": f"cco_{secrets.token_hex(4)}",
            "operator_code": f"OP-{random.randint(10000, 99999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@operator.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "license_type": license_type,
            "license_number": f"LIC-{random.randint(100000, 999999)}",
            "license_expiry": (self._now().date() + timedelta(days=random.randint(30, 700))).isoformat(),
            "certifications": random.sample(["Ropeway Safety", "Emergency Evacuation", "First Aid", "Fire Fighting", "Electrical Safety"], k=random.randint(1, 3)),
            "shift": shift or random.choice(["Morning", "Evening", "Night", "Rotating", "Weekend"]),
            "station": random.choice(system.get("station_names", ["Station 1"])),
            "experience_years": random.randint(0, 20),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "system": system,
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Senior operator", "Rescue team member", "Bilingual", "Night shift certified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cable Car Maintenance")
    def generate_cable_car_maintenance(self, system=None, cabin=None, maintenance_type=None, technician=None, start_date=None, status=None, overrides=None):
        """Generates a maintenance record with type, technician, cost, downtime and next due date.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``cabin`` (default ``None``): Optional cabin value; the default or a generated value is used when omitted.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``ticket_code``, ``system_id``, ``system_name``, ``cabin_id``, ``cabin_code``, ``maintenance_type``, ``technician_name``, ``date``, ``start_time``, ``downtime_hours``, ``labor_cost``, ``parts_cost``, ``total_cost``, ``parts_replaced``, ``next_service_date``, ``system_available``, ``system``, ``cabin``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cable Car Maintenance |
        """
        system = system or self.generate_cable_car_system()
        cabin = cabin or self.generate_cable_car_cabin(system=system)
        maintenance_type = maintenance_type or random.choice(self.MAINTENANCE_TYPES)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        hours = random.randint(1, 10)
        labor = round(hours * random.uniform(100, 350), 2)
        parts = round(random.uniform(0, 3000), 2)
        record = {
            "maintenance_id": f"ccm_{secrets.token_hex(4)}",
            "ticket_code": f"MNT-{random.randint(10000, 99999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "cabin_id": cabin.get("cabin_id"),
            "cabin_code": cabin.get("cabin_code"),
            "maintenance_type": maintenance_type,
            "technician_name": technician or self._person(),
            "date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "12:00", "18:00"]),
            "downtime_hours": hours,
            "labor_cost": labor,
            "parts_cost": parts,
            "total_cost": round(labor + parts, 2),
            "parts_replaced": random.sample(["Brake pads", "Cable grip", "Roller", "Motor brushes", "Sensor", "Door seal", "Lighting", "Battery"], k=random.randint(0, 3)),
            "next_service_date": (day + timedelta(days=random.choice([7, 30, 60, 90, 180]))).isoformat(),
            "system_available": random.choice([True, True, False]),
            "system": system,
            "cabin": cabin,
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "deferred", "on_hold"]),
            "notes": random.choice(["", "Test run after service", "Order spare part", "Overnight work", "Certified technician"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cable Car Safety Inspection")
    def generate_cable_car_safety_inspection(self, system=None, cabin=None, inspector=None, start_date=None, status=None, overrides=None):
        """Generates a safety inspection with score, findings, certificate and next due date.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``cabin`` (default ``None``): Optional cabin value; the default or a generated value is used when omitted.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``system_id``, ``system_name``, ``cabin_id``, ``cabin_code``, ``inspector_name``, ``inspection_authority``, ``date``, ``inspection_type``, ``findings_count``, ``critical_findings``, ``findings``, ``score``, ``result``, ``certificate_number``, ``next_inspection_date``, ``corrective_actions``, ``system``, ``cabin``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cable Car Safety Inspection |
        """
        system = system or self.generate_cable_car_system()
        cabin = cabin or self.generate_cable_car_cabin(system=system)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        findings_count = random.randint(0, 6)
        score = max(0, 100 - findings_count * random.randint(4, 9))
        record = {
            "inspection_id": f"ccq_{secrets.token_hex(4)}",
            "inspection_code": f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "cabin_id": cabin.get("cabin_id"),
            "cabin_code": cabin.get("cabin_code"),
            "inspector_name": inspector or self._person(),
            "inspection_authority": random.choice(["Ministry of Transport", "Civil Defense", "Third-party Inspector", "Internal Safety Team"]),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Annual", "Quarterly", "Monthly", "Post-maintenance", "Emergency"]),
            "findings_count": findings_count,
            "critical_findings": random.randint(0, min(1, findings_count)),
            "findings": random.sample(["Cable wear", "Brake response", "Door alignment", "Emergency phone", "Fire extinguisher", "Signage", "Lighting", "Evacuation winch"], k=min(findings_count, 8)),
            "score": score,
            "result": "pass" if score >= 85 else ("conditional" if score >= 70 else "fail"),
            "certificate_number": f"SAFE-{random.randint(100000, 999999)}" if score >= 70 else None,
            "next_inspection_date": (day + timedelta(days=random.choice([30, 90, 180, 365]))).isoformat(),
            "corrective_actions": 0 if findings_count == 0 else random.randint(1, findings_count),
            "system": system,
            "cabin": cabin,
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed", "overdue"]),
            "notes": random.choice(["", "All systems passed", "Minor corrective actions", "Re-inspect before reopening", "Certificate issued"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cable Car Pass")
    def generate_cable_car_pass(self, system=None, pass_holder=None, pass_type=None, days=None, start_date=None, status=None, overrides=None):
        """Generates a reusable cable car pass with validity, holder, price and QR code.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``pass_holder`` (default ``None``): Optional pass holder value; the default or a generated value is used when omitted.
        - ``pass_type`` (default ``None``): Optional pass type override; a realistic value is chosen when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``pass_id``, ``pass_number``, ``system_id``, ``system_name``, ``holder_name``, ``holder_phone``, ``pass_type``, ``days``, ``start_date``, ``end_date``, ``rides_included``, ``price``, ``currency``, ``qr_code``, ``photo_required``, ``system``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cable Car Pass |
        """
        system = system or self.generate_cable_car_system()
        holder = pass_holder or self._person()
        pass_type = pass_type or random.choice(self.PASS_TYPES)
        duration = int(days) if days is not None else random.choice([1, 3, 7, 30, 365])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        base = float(system.get("ticket_price", 60.0))
        price = round(base * {1: 1.5, 3: 3.0, 7: 5.5, 30: 15.0, 365: 80.0}.get(duration, 1.5), 2)
        record = {
            "pass_id": f"ccp_{secrets.token_hex(4)}",
            "pass_number": f"PASS-{random.randint(100000, 999999)}",
            "system_id": system.get("system_id"),
            "system_name": system.get("name"),
            "holder_name": holder,
            "holder_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "pass_type": pass_type,
            "days": duration,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "rides_included": random.choice([1, 2, 5, 10, 20]) if duration <= 7 else "Unlimited",
            "price": price,
            "currency": system.get("currency", "SAR"),
            "qr_code": f"CCP-{secrets.token_hex(6).upper()}",
            "photo_required": duration >= 30,
            "system": system,
            "status": status or random.choice(["active", "active", "active", "expiring", "expired", "suspended"]),
            "notes": random.choice(["", "Show QR at gate", "Non-transferable", "Includes day rides", "VIP lounge access"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cable Car Invoice")
    def generate_cable_car_invoice(self, system=None, ticket=None, pass_record=None, group_booking=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled cable car invoice from tickets, passes and group bookings.

        Arguments:
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``ticket`` (default ``None``): Optional ticket value; the default or a generated value is used when omitted.
        - ``pass_record`` (default ``None``): Optional pass record value; the default or a generated value is used when omitted.
        - ``group_booking`` (default ``None``): Optional group booking value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``system_id``, ``system_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``system``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cable Car Invoice |
        """
        system = system or self.generate_cable_car_system()
        items = []
        if ticket:
            items.append({"description": f"{ticket.get('ticket_type', 'Ticket')} x {ticket.get('quantity', 1)}", "quantity": 1, "unit_price": float(ticket.get("subtotal", 0.0))})
        if pass_record:
            items.append({"description": f"{pass_record.get('pass_type', 'Pass')} ({pass_record.get('days', 1)} days)", "quantity": 1, "unit_price": float(pass_record.get("price", 0.0))})
        if group_booking:
            items.append({"description": f"Group booking: {group_booking.get('group_name', '')}", "quantity": 1, "unit_price": float(group_booking.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Cable car single ride", "quantity": 1, "unit_price": float(system.get("ticket_price", 60.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"cci_{secrets.token_hex(4)}",
            "invoice_number": f"INV-CCS-{random.randint(100000, 999999)}",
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
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "system": system,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Group rate applied", "Tour operator booking"]),
        }
        return self._merge_overrides(record, overrides)
