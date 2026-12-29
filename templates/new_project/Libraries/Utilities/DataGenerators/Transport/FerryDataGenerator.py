import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FerryDataGenerator:
    """
    Robot Framework library for ferry/water-transport test data: operators,
    vessels, routes, schedules, crossings, tickets, bookings and boarding passes.

    Examples:
    | ${operator}= | Generate Ferry Operator | country=Saudi Arabia |
    | ${route}= | Generate Ferry Route | origin_port=Jeddah | destination_port=Yanbu |
    | ${schedule}= | Generate Ferry Schedule | route=${route} | vessel=${vessel} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    VESSEL_TYPES = ["Passenger Ferry", "High-Speed Catamaran", "Ro-Ro Ferry", "Car Ferry", "Trimaran", "Hydrofoil", "Conventional Ferry", "Luxury Ferry", "Vehicle & Passenger Ferry", "Cargo-Passenger Ferry"]
    TICKET_CLASSES = ["Economy", "Economy Plus", "Business", "First Class", "VIP Cabin", "Private Cabin", "Vehicle Deck", "Premium Lounge"]
    VEHICLE_TYPES = ["Car", "SUV", "Pickup", "Van", "Motorcycle", "Bus", "Truck", "Trailer", "Bicycle", "None"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "boarded", "completed", "completed", "cancelled", "refunded", "no_show"]
    SCHEDULE_STATUSES = ["scheduled", "scheduled", "scheduled", "boarding", "departed", "arrived", "delayed", "cancelled", "weather_hold"]
    OPERATOR_STATUSES = ["active", "active", "active", "seasonal", "suspended", "inactive"]
    PORTS = ["Jeddah Islamic Port", "Yanbu Port", "Duba Port", "Jazan Port", "Dammam Port", "Ras Tanura", "Salalah Port", "Aqaba Port", "Suez Port", "Hurghada Port", "Sharm El Sheikh", "Muscat Port"]
    SEAT_PREFERENCES = ["Window", "Aisle", "Front Row", "Exit Row", "Table Seating", "Quiet Zone", "No Preference"]
    CITIES = ["Jeddah", "Yanbu", "Duba", "Jazan", "Dammam", "Khobar", "Riyadh", "Tabuk"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    OPERATORS = ["Red Sea Ferries", "Gulf Marine Lines", "Saudi Ferry Co.", "Red Sea Express", "Jeddah Marine Transport", "Yanbu Ferry Services", "Nile & Red Sea Lines", "Arabian Sea Passenger Co."]
    VESSEL_NAMES = ["Al Bahr", "Red Sea Star", "Coral Queen", "Gulf Pearl", "Sea Breeze", "Al Noor Express", "Jeddah Wave", "Yanbu Voyager", "Blue Horizon", "Sindbad", "Marine Crown", "Desert Voyager"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(FerryDataGenerator.FIRST_NAMES)} {random.choice(FerryDataGenerator.LAST_NAMES)}"

    @keyword("Get Ferry Vessel Types")
    def get_ferry_vessel_types(self):
        """Returns supported ferry vessel types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ferry Vessel Types |
        """
        return list(self.VESSEL_TYPES)

    @keyword("Get Ferry Ticket Classes")
    def get_ferry_ticket_classes(self):
        """Returns supported ferry ticket classes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ferry Ticket Classes |
        """
        return list(self.TICKET_CLASSES)

    @keyword("Generate Ferry Operator")
    def generate_ferry_operator(self, name=None, country=None, status=None):
        """Generates a ferry operator with license, fleet size, services, contact and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``country`` (default ``None``): Country name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``operator_id``, ``operator_code``, ``name``, ``country``, ``headquarters_city``, ``contact_phone``, ``contact_email``, ``website``, ``license_number``, ``license_expiry``, ``founded_year``, ``fleet_size``, ``routes_operated``, ``staff_count``, ``vessel_types``, ``services``, ``online_booking``, ``customer_rating``, ``reviews_count``, ``safety_certifications``, ``emergency_contact``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ferry Operator |
        """
        country = country or random.choice(["Saudi Arabia", "Egypt", "Jordan", "Oman", "UAE"])
        name = name or random.choice(self.OPERATORS)
        return {
            "operator_id": f"fop_{secrets.token_hex(4)}",
            "operator_code": f"FO-{random.randint(100, 999)}",
            "name": name,
            "country": country,
            "headquarters_city": random.choice(self.CITIES) if country == "Saudi Arabia" else random.choice(["Cairo", "Aqaba", "Muscat", "Dubai"]),
            "contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "contact_email": f"ops_{secrets.token_hex(3)}@ferry.example.com",
            "website": f"https://www.{name.lower().replace(' ', '')}.example.com",
            "license_number": f"MAR-{random.randint(100000, 999999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(-30, 1200))).isoformat(),
            "founded_year": random.randint(1985, 2022),
            "fleet_size": random.randint(1, 35),
            "routes_operated": random.randint(1, 20),
            "staff_count": random.randint(20, 2500),
            "vessel_types": random.sample(self.VESSEL_TYPES, k=random.randint(2, 5)),
            "services": random.sample(["Passenger Transport", "Vehicle Transport", "Cargo", "Tourist Cruises", "Hajj & Umrah", "Charter", "Freight", "Island Hopping"], k=random.randint(2, 5)),
            "online_booking": random.choice([True, True, False]),
            "customer_rating": round(random.uniform(3.2, 5.0), 1),
            "reviews_count": random.randint(10, 3000),
            "safety_certifications": random.sample(["IMO Safety", "SOLAS", "ISM Code", "ISO 9001", "National Maritime License", "Red Sea Safety Approval"], k=random.randint(2, 4)),
            "emergency_contact": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "currency": "SAR",
            "status": status or random.choice(self.OPERATOR_STATUSES),
            "notes": random.choice(["", "Seasonal Hajj operations", "New catamaran arriving", "Expanding route network", "Fleet modernization ongoing"]),
        }

    @keyword("Generate Ferry Vessel")
    def generate_ferry_vessel(self, operator=None, vessel_type=None, capacity_passengers=None, status=None):
        """Generates a ferry vessel with capacity, vehicle deck, speed, crew, safety and status.

        Arguments:
        - ``operator`` (default ``None``): Optional operator value; the default or a generated value is used when omitted.
        - ``vessel_type`` (default ``None``): Optional vessel type override; must be one of ``Get Fishing Vessel Types``.
        - ``capacity_passengers`` (default ``None``): Optional capacity passengers value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``vessel_id``, ``vessel_code``, ``name``, ``operator_id``, ``operator_name``, ``vessel_type``, ``imo_number``, ``call_sign``, ``flag_country``, ``year_built``, ``length_m``, ``beam_m``, ``draft_m``, ``gross_tonnage``, ``capacity_passengers``, ``capacity_vehicles``, ``crew_capacity``, ``cruising_speed_knots``, ``max_speed_knots``, ``fuel_type``, ``fuel_capacity_liters``, ``seating_classes``, ``amenities``, ``life_boats``, ``life_jackets``, ``safety_equipment``, ``accessible``, ``wifi_available``, ``last_dry_dock_date``, ``next_dry_dock_due``, ``insurance_valid``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ferry Vessel |
        """
        operator = operator or self.generate_ferry_operator()
        vessel_type = vessel_type or random.choice(self.VESSEL_TYPES)
        if vessel_type not in self.VESSEL_TYPES:
            vessel_type = "Passenger Ferry"
        capacity = int(capacity_passengers) if capacity_passengers is not None else random.choice([80, 150, 250, 400, 600, 800, 1200, 1800])
        length = round(random.uniform(28, 160), 1)
        built = random.randint(1995, 2025)
        return {
            "vessel_id": f"fves_{secrets.token_hex(4)}",
            "vessel_code": f"FV-{random.randint(1000, 9999)}",
            "name": random.choice(self.VESSEL_NAMES),
            "operator_id": operator.get("operator_id"),
            "operator_name": operator.get("name"),
            "vessel_type": vessel_type,
            "imo_number": f"{random.randint(8000000, 9999999)}",
            "call_sign": f"{secrets.token_hex(2).upper()}{random.randint(1000, 9999)}",
            "flag_country": random.choice(["Saudi Arabia", "Egypt", "Jordan", "Oman", "Panama", "Malta", "Bahamas"]),
            "year_built": built,
            "length_m": length,
            "beam_m": round(random.uniform(8, 28), 1),
            "draft_m": round(random.uniform(2.2, 7.5), 1),
            "gross_tonnage": int(length * random.uniform(8, 25)),
            "capacity_passengers": capacity,
            "capacity_vehicles": random.randint(0, 300) if vessel_type in ("Ro-Ro Ferry", "Car Ferry", "Vehicle & Passenger Ferry") or random.choice([False, True]) else 0,
            "crew_capacity": max(6, int(capacity / random.uniform(25, 70))),
            "cruising_speed_knots": round(random.uniform(16, 38), 1),
            "max_speed_knots": round(random.uniform(20, 45), 1),
            "fuel_type": random.choice(["Marine Diesel", "Marine Gas Oil", "LNG", "Hybrid Electric"]),
            "fuel_capacity_liters": int(random.uniform(30000, 600000)),
            "seating_classes": random.sample(self.TICKET_CLASSES[:5], k=min(len(self.TICKET_CLASSES[:5]), random.randint(2, 5))),
            "amenities": random.sample(["Cafe", "Restaurant", "Prayer Room", "Wi-Fi", "Kids Area", "Shaded Deck", "VIP Lounge", "Duty Free", "Charging Stations", "Pet Area", "Wheelchair Access", "Car Deck"], k=random.randint(3, 8)),
            "life_boats": max(2, int(capacity / random.uniform(100, 250))),
            "life_jackets": capacity + random.randint(20, 200),
            "safety_equipment": random.sample(["Life Rafts", "Fire Suppression", "Emergency Generator", "Satellite Radio", "AIS", "Radar", "EPIRB"], k=random.randint(3, 6)),
            "accessible": random.choice([True, True, False]),
            "wifi_available": random.choice([True, True, False]),
            "last_dry_dock_date": (date.today() - timedelta(days=random.randint(30, 900))).isoformat(),
            "next_dry_dock_due": (date.today() + timedelta(days=random.randint(10, 700))).isoformat(),
            "insurance_valid": random.choice([True, True, False]),
            "status": status or random.choice(["active", "active", "active", "in_service", "maintenance", "dry_dock", "chartered", "retired"]),
            "notes": random.choice(["", "Recent refurbishment", "New safety equipment fitted", "Scheduled engine overhaul", "Used for Hajj season"]),
        }

    @keyword("Generate Ferry Route")
    def generate_ferry_route(self, origin_port=None, destination_port=None, distance_nm=None, status=None):
        """Generates a ferry route with ports, distance, crossing duration, terminals and status.

        Arguments:
        - ``origin_port`` (default ``None``): Optional origin port value; the default or a generated value is used when omitted.
        - ``destination_port`` (default ``None``): Optional destination port value; the default or a generated value is used when omitted.
        - ``distance_nm`` (default ``None``): Optional distance nm value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``route_id``, ``route_code``, ``route_name``, ``origin_port``, ``origin_country``, ``origin_terminal``, ``destination_port``, ``destination_country``, ``destination_terminal``, ``distance_nm``, ``distance_km``, ``estimated_duration_hours``, ``overnight_route``, ``international``, ``vehicle_transport``, ``cargo_allowed``, ``frequency_per_day``, ``operating_days``, ``seasonal``, ``weather_dependent``, ``customs_checkpoint``, ``base_fare_economy``, ``vehicle_fare_sedan``, ``currency``, ``operator_id``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ferry Route |
        """
        origin = origin_port or random.choice(self.PORTS)
        destination = destination_port or random.choice([p for p in self.PORTS if p != origin])
        if destination == origin:
            destination = random.choice([p for p in self.PORTS if p != origin])
        distance = float(distance_nm) if distance_nm is not None else round(random.uniform(30, 520), 1)
        duration = round(distance / random.uniform(14, 28), 1)
        return {
            "route_id": f"frt_{secrets.token_hex(4)}",
            "route_code": f"RT-{random.randint(100, 999)}",
            "route_name": f"{origin} - {destination}",
            "origin_port": origin,
            "origin_country": random.choice(["Saudi Arabia", "Egypt", "Jordan", "Oman", "UAE"]),
            "origin_terminal": random.choice(["Main Terminal", "North Terminal", "Car Terminal", "Ferry Terminal 1", "Cruise Terminal"]),
            "destination_port": destination,
            "destination_country": random.choice(["Saudi Arabia", "Egypt", "Jordan", "Oman", "UAE"]),
            "destination_terminal": random.choice(["Main Terminal", "South Terminal", "Vehicle Terminal", "Ferry Terminal 2", "Port Gate 3"]),
            "distance_nm": distance,
            "distance_km": round(distance * 1.852, 1),
            "estimated_duration_hours": duration,
            "overnight_route": duration > 10,
            "international": random.choice([True, True, False]),
            "vehicle_transport": random.choice([True, True, False]),
            "cargo_allowed": random.choice([False, False, True]),
            "frequency_per_day": random.randint(1, 8),
            "operating_days": random.sample(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], k=random.randint(3, 7)),
            "seasonal": random.choice([False, False, False, True]),
            "weather_dependent": random.choice([True, True, False]),
            "customs_checkpoint": random.choice([True, True, False]),
            "base_fare_economy": round(random.uniform(50, 450), 2),
            "vehicle_fare_sedan": round(random.uniform(200, 1200), 2),
            "currency": "SAR",
            "operator_id": f"fop_{secrets.token_hex(3)}",
            "status": status or random.choice(["active", "active", "active", "seasonal", "suspended", "closed"]),
            "notes": random.choice(["", "Popular tourist route", "Morning and evening departures", "Requires passport control", "Weather delays possible in winter"]),
        }

    @keyword("Generate Ferry Schedule")
    def generate_ferry_schedule(self, route=None, vessel=None, days_from_now=None, status=None):
        """Generates a ferry schedule with date, departure/arrival times, availability and status.

        Arguments:
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.
        - ``vessel`` (default ``None``): Optional vessel dictionary used to link IDs and ports.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``schedule_id``, ``schedule_code``, ``route_id``, ``route_name``, ``origin_port``, ``destination_port``, ``vessel_id``, ``vessel_name``, ``operator_name``, ``sailing_date``, ``departure_time``, ``arrival_time``, ``departure_at``, ``arrival_at``, ``duration_minutes``, ``overnight``, ``checkin_opens_minutes``, ``gate_closes_minutes``, ``terminal_gate``, ``capacity_passengers``, ``seats_available``, ``seats_booked``, ``vehicle_capacity``, ``vehicle_spaces_available``, ``business_class_available``, ``cabin_availability``, ``base_price``, ``vehicle_price``, ``currency``, ``booking_open``, ``weather_forecast``, ``delay_minutes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ferry Schedule |
        """
        route = route or self.generate_ferry_route()
        vessel = vessel or self.generate_ferry_vessel()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        depart_hour = random.choice([6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 22])
        depart_minute = random.choice([0, 0, 15, 30, 45])
        duration_minutes = int(float(route.get("estimated_duration_hours", 3)) * 60)
        depart_dt = datetime(day.year, day.month, day.day, depart_hour, depart_minute, tzinfo=timezone.utc)
        arrive_dt = depart_dt + timedelta(minutes=duration_minutes)
        capacity = int(vessel.get("capacity_passengers", 400))
        booked = random.randint(0, capacity)
        return {
            "schedule_id": f"fsc_{secrets.token_hex(5)}",
            "schedule_code": f"FS-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "route_id": route.get("route_id"),
            "route_name": route.get("route_name"),
            "origin_port": route.get("origin_port"),
            "destination_port": route.get("destination_port"),
            "vessel_id": vessel.get("vessel_id"),
            "vessel_name": vessel.get("name"),
            "operator_name": vessel.get("operator_name"),
            "sailing_date": day.isoformat(),
            "departure_time": depart_dt.strftime("%H:%M"),
            "arrival_time": arrive_dt.strftime("%H:%M"),
            "departure_at": self._iso(depart_dt),
            "arrival_at": self._iso(arrive_dt),
            "duration_minutes": duration_minutes,
            "overnight": arrive_dt.date() > day,
            "checkin_opens_minutes": random.choice([60, 90, 120, 180]),
            "gate_closes_minutes": random.choice([15, 20, 30, 45]),
            "terminal_gate": random.choice(["Gate 1", "Gate 2", "Gate 3", "Gate 5", "Berth A", "Berth B", "Pier 2"]),
            "capacity_passengers": capacity,
            "seats_available": capacity - booked,
            "seats_booked": booked,
            "vehicle_capacity": int(vessel.get("capacity_vehicles", 0)),
            "vehicle_spaces_available": random.randint(0, int(vessel.get("capacity_vehicles", 0)) or 1),
            "business_class_available": random.randint(0, 40),
            "cabin_availability": random.choice(["Available", "Limited", "Sold Out", "Not Offered"]),
            "base_price": round(float(route.get("base_fare_economy", 150)) * random.uniform(1.0, 1.4), 2),
            "vehicle_price": round(float(route.get("vehicle_fare_sedan", 500)) * random.uniform(1.0, 1.3), 2),
            "currency": "SAR",
            "booking_open": random.choice([True, True, day > date.today()]),
            "weather_forecast": random.choice(["Clear", "Partly Cloudy", "Windy", "Rough Sea", "Dusty"]),
            "delay_minutes": random.choice([0, 0, 0, 0, 15, 30, 60]) if random.random() < 0.15 else 0,
            "status": status or random.choice(self.SCHEDULE_STATUSES),
            "notes": random.choice(["", "Arrive 90 minutes before departure", "Passport required", "Vehicle check-in at Car Terminal", "Weather advisory in effect"]),
        }

    @keyword("Generate Ferry Crossing")
    def generate_ferry_crossing(self, route=None, vessel=None, schedule=None, status=None):
        """Generates an actual ferry crossing with actual times, loads, delays, fuel and status.

        Arguments:
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.
        - ``vessel`` (default ``None``): Optional vessel dictionary used to link IDs and ports.
        - ``schedule`` (default ``None``): Optional schedule value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``crossing_id``, ``crossing_number``, ``schedule_id``, ``route_id``, ``route_name``, ``vessel_id``, ``vessel_name``, ``operator_name``, ``sailing_date``, ``scheduled_departure``, ``scheduled_arrival``, ``actual_departure``, ``actual_arrival``, ``delay_minutes``, ``duration_minutes``, ``captain_name``, ``crew_count``, ``passengers_onboard``, ``passengers_capacity``, ``passenger_load_percent``, ``vehicles_onboard``, ``vehicle_capacity``, ``cargo_tons``, ``weather``, ``sea_state``, ``wind_speed_knots``, ``fuel_used_liters``, ``average_speed_knots``, ``incidents_onboard``, ``medical_emergencies``, ``technical_issues``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ferry Crossing |
        """
        route = route or self.generate_ferry_route()
        vessel = vessel or self.generate_ferry_vessel()
        schedule = schedule or self.generate_ferry_schedule(route=route, vessel=vessel)
        depart = datetime.fromisoformat(str(schedule.get("departure_at", self._iso(self._now()))).replace("Z", "+00:00"))
        delay = int(schedule.get("delay_minutes", 0) or 0)
        actual_depart = depart + timedelta(minutes=delay + random.randint(-5, 15))
        actual_arrive = actual_depart + timedelta(minutes=int(schedule.get("duration_minutes", 180)) + random.randint(-10, 25))
        capacity = int(schedule.get("capacity_passengers", 400))
        passengers = random.randint(max(0, int(capacity * 0.35)), capacity)
        vehicles = random.randint(0, max(1, int(schedule.get("vehicle_capacity", 0) or 0)))
        return {
            "crossing_id": f"fcr_{secrets.token_hex(5)}",
            "crossing_number": f"CX-{depart.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "schedule_id": schedule.get("schedule_id"),
            "route_id": route.get("route_id"),
            "route_name": route.get("route_name"),
            "vessel_id": vessel.get("vessel_id"),
            "vessel_name": vessel.get("name"),
            "operator_name": vessel.get("operator_name"),
            "sailing_date": depart.date().isoformat(),
            "scheduled_departure": self._iso(depart),
            "scheduled_arrival": schedule.get("arrival_at"),
            "actual_departure": self._iso(actual_depart),
            "actual_arrival": self._iso(actual_arrive),
            "delay_minutes": int((actual_depart - depart).total_seconds() // 60),
            "duration_minutes": int((actual_arrive - actual_depart).total_seconds() // 60),
            "captain_name": self._person(),
            "crew_count": int(vessel.get("crew_capacity", random.randint(8, 40))),
            "passengers_onboard": passengers,
            "passengers_capacity": capacity,
            "passenger_load_percent": round(passengers * 100.0 / max(1, capacity), 1),
            "vehicles_onboard": vehicles,
            "vehicle_capacity": int(schedule.get("vehicle_capacity", 0) or 0),
            "cargo_tons": round(random.uniform(0, 120), 1) if route.get("cargo_allowed") else 0.0,
            "weather": random.choice(["Clear", "Partly Cloudy", "Windy", "Rough Sea", "Calm"]),
            "sea_state": random.choice(["Calm", "Slight", "Moderate", "Rough", "Very Rough"]),
            "wind_speed_knots": round(random.uniform(2, 35), 1),
            "fuel_used_liters": int(random.uniform(500, 15000)),
            "average_speed_knots": round(random.uniform(14, 34), 1),
            "incidents_onboard": random.randint(0, 2) if random.random() < 0.15 else 0,
            "medical_emergencies": random.randint(0, 1) if random.random() < 0.05 else 0,
            "technical_issues": random.choice([None, None, None, "Minor engine alarm", "Generator switchover", "Navigation system restart"]),
            "status": status or random.choice(["scheduled", "boarding", "departed", "in_transit", "arrived", "completed", "completed", "completed", "delayed", "cancelled", "diverted"]),
            "notes": random.choice(["", "Smooth crossing", "Delayed due to late boarding", "Heavy vehicle load", "Adverse weather in mid-route"]),
        }

    @keyword("Generate Ferry Ticket")
    def generate_ferry_ticket(self, route=None, crossing=None, passenger_name=None, ticket_class=None, status=None):
        """Generates a ferry ticket with passenger, class, seat, fare, fees, barcode and status.

        Arguments:
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.
        - ``crossing`` (default ``None``): Optional crossing value; the default or a generated value is used when omitted.
        - ``passenger_name`` (default ``None``): Optional passenger name override; a realistic value is chosen when omitted.
        - ``ticket_class`` (default ``None``): Optional ticket class value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``booking_reference``, ``crossing_id``, ``crossing_number``, ``route_name``, ``origin_port``, ``destination_port``, ``passenger_name``, ``passenger_type``, ``gender``, ``nationality``, ``passport_number``, ``date_of_birth``, ``ticket_class``, ``seat_number``, ``seat_preference``, ``vehicle_plate``, ``vehicle_type``, ``sailing_date``, ``departure_time``, ``cabin_number``, ``checked_baggage_kg``, ``carry_on_kg``, ``priority_boarding``, ``meal_included``, ``wifi_included``, ``fare``, ``port_fee``, ``service_fee``, ``insurance``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``barcode``, ``qr_code``, ``checked_in``, ``checked_in_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ferry Ticket |
        """
        route = route or self.generate_ferry_route()
        crossing = crossing or self.generate_ferry_crossing(route=route)
        ticket_class = ticket_class or random.choice(self.TICKET_CLASSES)
        if ticket_class not in self.TICKET_CLASSES:
            ticket_class = "Economy"
        passenger_name = passenger_name or self._person()
        base = float(route.get("base_fare_economy", 150))
        multiplier = {"Economy": 1.0, "Economy Plus": 1.25, "Business": 1.8, "First Class": 2.4, "VIP Cabin": 3.5, "Private Cabin": 4.0, "Vehicle Deck": 1.0, "Premium Lounge": 2.8}.get(ticket_class, 1.0)
        fare = round(base * multiplier * random.uniform(0.95, 1.2), 2)
        port_fee = round(random.uniform(5, 35), 2)
        service_fee = round(random.uniform(5, 25), 2)
        insurance = round(fare * 0.03, 2) if random.choice([True, False]) else 0.0
        vat = round((fare + service_fee) * 0.15, 2)
        total = round(fare + port_fee + service_fee + insurance + vat, 2)
        return {
            "ticket_id": f"ftk_{secrets.token_hex(5)}",
            "ticket_number": f"TKT-{random.randint(100000000, 999999999)}",
            "booking_reference": f"FB-{random.randint(100000, 999999)}",
            "crossing_id": crossing.get("crossing_id"),
            "crossing_number": crossing.get("crossing_number"),
            "route_name": route.get("route_name"),
            "origin_port": route.get("origin_port"),
            "destination_port": route.get("destination_port"),
            "passenger_name": passenger_name,
            "passenger_type": random.choice(["Adult", "Adult", "Adult", "Child", "Infant", "Senior"]),
            "gender": random.choice(["male", "female"]),
            "nationality": random.choice(["Saudi", "Egyptian", "Jordanian", "Omani", "Emirati", "Pakistani", "Indian", "Sudanese"]),
            "passport_number": f"{random.choice(['A', 'B', 'S', 'E'])}{random.randint(1000000, 9999999)}",
            "date_of_birth": (date.today() - timedelta(days=random.randint(18, 75) * 365)).isoformat(),
            "ticket_class": ticket_class,
            "seat_number": f"{random.randint(1, 40)}{random.choice(['A', 'B', 'C', 'D', 'E', 'F'])}",
            "seat_preference": random.choice(self.SEAT_PREFERENCES),
            "vehicle_plate": f"{random.randint(1000, 9999)} {random.choice(['أ', 'ب', 'ج', 'د'])}" if random.random() < 0.35 else None,
            "vehicle_type": random.choice(self.VEHICLE_TYPES) if random.random() < 0.35 else None,
            "sailing_date": crossing.get("sailing_date"),
            "departure_time": crossing.get("scheduled_departure"),
            "cabin_number": f"C-{random.randint(100, 999)}" if "Cabin" in ticket_class else None,
            "checked_baggage_kg": random.choice([15, 20, 30, 40]),
            "carry_on_kg": random.choice([5, 7, 10]),
            "priority_boarding": ticket_class in ("Business", "First Class", "VIP Cabin", "Premium Lounge") or random.choice([False, False, True]),
            "meal_included": ticket_class in ("Business", "First Class", "VIP Cabin", "Premium Lounge") or random.choice([False, False, True]),
            "wifi_included": random.choice([True, False]),
            "fare": fare,
            "port_fee": port_fee,
            "service_fee": service_fee,
            "insurance": insurance,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash", "Travel Agency"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "barcode": f"FERRY{random.randint(100000000000, 999999999999)}",
            "qr_code": f"FQR-{secrets.token_hex(5).upper()}",
            "checked_in": random.choice([True, False]) if str(crossing.get("status", "")) in ("boarding", "departed", "completed") else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(10, 120))) if random.random() < 0.5 else None,
            "status": status or random.choice(["issued", "issued", "confirmed", "checked_in", "boarded", "used", "cancelled", "refunded", "expired"]),
            "notes": random.choice(["", "Passport required at check-in", "Arrive 90 minutes early", "Vehicle deck ticket", "Wheelchair assistance requested"]),
        }

    @keyword("Generate Ferry Booking")
    def generate_ferry_booking(self, route=None, crossing=None, passengers_count=None, vehicles_count=None, status=None):
        """Generates a ferry booking with passengers, vehicles, fare breakdown, contact and status.

        Arguments:
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.
        - ``crossing`` (default ``None``): Optional crossing value; the default or a generated value is used when omitted.
        - ``passengers_count`` (default ``None``): Optional number of passengers items; randomized when omitted.
        - ``vehicles_count`` (default ``None``): Optional number of vehicles items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``booking_channel``, ``route_id``, ``route_name``, ``crossing_id``, ``crossing_number``, ``sailing_date``, ``lead_passenger_name``, ``lead_passenger_phone``, ``lead_passenger_email``, ``passenger_names``, ``passengers_count``, ``adults``, ``children``, ``infants``, ``vehicles_count``, ``vehicle_types``, ``ticket_class``, ``passenger_fare``, ``vehicle_fare``, ``port_fee``, ``service_fee``, ``insurance``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``special_requests``, ``mandatory_fields_complete``, ``passport_details_verified``, ``booking_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ferry Booking |
        """
        route = route or self.generate_ferry_route()
        crossing = crossing or self.generate_ferry_crossing(route=route)
        passengers_count = int(passengers_count) if passengers_count is not None else random.randint(1, 6)
        vehicles_count = int(vehicles_count) if vehicles_count is not None else random.randint(0, 2)
        passenger_names = [self._person() for _ in range(passengers_count)]
        base_fare = float(route.get("base_fare_economy", 150)) * random.uniform(1.0, 1.5)
        passenger_fare = round(base_fare * passengers_count, 2)
        vehicle_fare = round(float(route.get("vehicle_fare_sedan", 500)) * vehicles_count * random.uniform(0.9, 1.2), 2)
        port_fee = round(random.uniform(5, 35) * passengers_count, 2)
        service_fee = round(random.uniform(5, 25), 2)
        insurance = round((passenger_fare + vehicle_fare) * 0.03, 2) if random.choice([True, False]) else 0.0
        discount = round(passenger_fare * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        vat = round((passenger_fare + vehicle_fare + service_fee - discount) * 0.15, 2)
        total = round(passenger_fare + vehicle_fare + port_fee + service_fee + insurance - discount + vat, 2)
        deposit_paid = round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2)
        lead = passenger_names[0]
        return {
            "booking_id": f"fbk_{secrets.token_hex(5)}",
            "booking_reference": f"FB-{random.randint(100000, 999999)}",
            "booking_channel": random.choice(["Website", "Mobile App", "Call Center", "Travel Agency", "Port Counter", "Partner Airline"]),
            "route_id": route.get("route_id"),
            "route_name": route.get("route_name"),
            "crossing_id": crossing.get("crossing_id"),
            "crossing_number": crossing.get("crossing_number"),
            "sailing_date": crossing.get("sailing_date"),
            "lead_passenger_name": lead,
            "lead_passenger_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "lead_passenger_email": f"booking_{secrets.token_hex(3)}@example.com",
            "passenger_names": passenger_names,
            "passengers_count": passengers_count,
            "adults": max(1, passengers_count - random.randint(0, min(2, passengers_count - 1))),
            "children": random.randint(0, 2),
            "infants": random.randint(0, 1),
            "vehicles_count": vehicles_count,
            "vehicle_types": [random.choice(self.VEHICLE_TYPES[1:6]) for _ in range(vehicles_count)],
            "ticket_class": random.choice(self.TICKET_CLASSES[:5]),
            "passenger_fare": passenger_fare,
            "vehicle_fare": vehicle_fare,
            "port_fee": port_fee,
            "service_fee": service_fee,
            "insurance": insurance,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "EARLY10", "FAMILY15", "HAJJ5"]),
            "vat": vat,
            "total": total,
            "deposit_paid": deposit_paid,
            "balance_due": round(total - deposit_paid, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "partial", "pending", "refunded"]),
            "special_requests": random.sample(["Wheelchair assistance", "Front row seats", "Adjacent seats", "Pet on board", "Extra baggage", "Quiet zone", "Meal preference"], k=random.randint(0, 2)),
            "mandatory_fields_complete": random.choice([True, True, False]),
            "passport_details_verified": random.choice([True, True, False]),
            "booking_date": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
            "status": status or random.choice(self.BOOKING_STATUSES),
            "notes": random.choice(["", "Group booking", "Honeymoon trip", "Hajj travel", "Family with children", "Vehicle dimensions provided"]),
        }

    @keyword("Generate Ferry Boarding Pass")
    def generate_ferry_boarding_pass(self, booking=None, passenger_name=None, seat_preference=None, status=None):
        """Generates a ferry boarding pass with seat, gate, boarding time, QR and checks.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``passenger_name`` (default ``None``): Optional passenger name override; a realistic value is chosen when omitted.
        - ``seat_preference`` (default ``None``): Optional seat preference value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``boarding_pass_id``, ``boarding_pass_number``, ``booking_id``, ``booking_reference``, ``passenger_name``, ``ticket_class``, ``route_name``, ``sailing_date``, ``gate``, ``seat_number``, ``seat_preference``, ``boarding_group``, ``boarding_time``, ``gate_closes_time``, ``qr_code``, ``barcode``, ``passport_checked``, ``visa_checked``, ``vehicle_checked_in``, ``baggage_tags``, ``boarding_scan_status``, ``priority_boarding``, ``assistance_requested``, ``printed``, ``digital_wallet_added``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ferry Boarding Pass |
        """
        booking = booking or self.generate_ferry_booking()
        passenger_name = passenger_name or booking.get("lead_passenger_name") or self._person()
        seat_pref = seat_preference or random.choice(self.SEAT_PREFERENCES)
        return {
            "boarding_pass_id": f"fbp_{secrets.token_hex(5)}",
            "boarding_pass_number": f"BP-{random.randint(10000000, 99999999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "passenger_name": passenger_name,
            "ticket_class": booking.get("ticket_class"),
            "route_name": booking.get("route_name"),
            "sailing_date": booking.get("sailing_date"),
            "gate": random.choice(["Gate 1", "Gate 2", "Gate 3", "Gate 5", "Berth A", "Berth B"]),
            "seat_number": f"{random.randint(1, 40)}{random.choice(['A', 'B', 'C', 'D', 'E', 'F'])}",
            "seat_preference": seat_pref,
            "boarding_group": random.choice(["Group 1", "Group 2", "Group 3", "Group 4", "Priority", "Vehicle Deck"]),
            "boarding_time": random.choice(["05:30", "06:30", "07:30", "08:30", "09:30", "10:30", "13:30", "15:30", "17:30"]),
            "gate_closes_time": random.choice(["06:15", "07:15", "08:15", "09:15", "10:15", "11:15", "14:15", "16:15", "18:15"]),
            "qr_code": f"FBQR-{secrets.token_hex(5).upper()}",
            "barcode": f"BP{random.randint(100000000000, 999999999999)}",
            "passport_checked": random.choice([True, True, False]),
            "visa_checked": random.choice([True, True, False]),
            "vehicle_checked_in": random.choice([True, False]) if booking.get("vehicles_count", 0) else None,
            "baggage_tags": [f"BAG-{random.randint(100000, 999999)}" for _ in range(random.randint(0, 2))],
            "boarding_scan_status": random.choice(["not_scanned", "not_scanned", "scanned", "scanned"]),
            "priority_boarding": booking.get("ticket_class") in ("Business", "First Class", "VIP Cabin", "Premium Lounge") or random.choice([False, False, True]),
            "assistance_requested": "Wheelchair assistance" in str(booking.get("special_requests", "")),
            "printed": random.choice([True, False]),
            "digital_wallet_added": random.choice([False, True]),
            "status": status or random.choice(["issued", "exported", "scanned", "boarded", "void", "reissued"]),
            "notes": random.choice(["", "Proceed to Gate 2", "Have passport ready", "Vehicle deck boarding", "Priority lane available"]),
        }
