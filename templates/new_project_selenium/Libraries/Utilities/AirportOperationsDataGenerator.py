import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AirportOperationsDataGenerator:
    """
    Robot Framework library for airport-operations test data: terminals, gates,
    aircraft, turnarounds, boarding passes, baggage tags and security queues.

    Examples:
    | ${gate}= | Generate Gate |
    | ${boarding}= | Generate Boarding Pass |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    AIRPORTS = [
        ("RUH", "King Khalid International Airport", "Riyadh"),
        ("JED", "King Abdulaziz International Airport", "Jeddah"),
        ("DMM", "King Fahd International Airport", "Dammam"),
        ("MED", "Prince Mohammad Bin Abdulaziz Airport", "Medina"),
        ("TIF", "Taif International Airport", "Taif"),
    ]
    AIRLINES = [("SV", "Saudia"), ("XY", "flynas"), ("F3", "flyadeal"), ("EK", "Emirates"), ("QR", "Qatar Airways"), ("MS", "EgyptAir")]
    AIRCRAFT_TYPES = ["A320", "A321neo", "B737-800", "B787-9", "A330", "A350", "B777-300ER"]
    TERMINAL_TYPES = ["Domestic", "International", "Hajj/Umrah", "Cargo", "VIP"]
    GATE_STATUSES = ["available", "available", "occupied", "closed", "maintenance"]
    TURNAROUND_STATUSES = ["scheduled", "boarding", "departed", "arrived", "delayed", "cancelled"]
    SECURITY_ZONES = ["Check-in", "Passport Control", "Security Screening", "Boarding", "Baggage Claim"]
    BOARDING_GROUPS = ["Group 1", "Group 2", "Group 3", "Group 4", "Priority"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Airports")
    def get_airports(self):
        """Returns supported airports.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``code``, ``name``, ``city``.

        Example:
        | ${values}= | Get Airports |
        """
        return [{"code": code, "name": name, "city": city} for code, name, city in self.AIRPORTS]

    @keyword("Generate Terminal")
    def generate_terminal(self, airport=None, terminal_type=None):
        """Generates an airport terminal.

        Arguments:
        - ``airport`` (default ``None``): Optional airport value; the default or a generated value is used when omitted.
        - ``terminal_type`` (default ``None``): Optional terminal type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``terminal_id``, ``airport_code``, ``airport_name``, ``name``, ``terminal_type``, ``gates``, ``checkin_counters``, ``capacity_passengers_per_hour``, ``status``.

        Example:
        | ${result}= | Generate Terminal |
        """
        airport = airport or random.choice(self.AIRPORTS)
        terminal_type = terminal_type or random.choice(self.TERMINAL_TYPES)
        return {
            "terminal_id": f"trm_{secrets.token_hex(4)}",
            "airport_code": airport[0],
            "airport_name": airport[1],
            "name": f"Terminal {random.randint(1, 9)} - {terminal_type}",
            "terminal_type": terminal_type,
            "gates": random.randint(4, 40),
            "checkin_counters": random.randint(10, 120),
            "capacity_passengers_per_hour": random.randint(500, 8000),
            "status": random.choice(["open", "open", "open", "renovation", "closed"]),
        }

    @keyword("Generate Gate")
    def generate_gate(self, terminal=None, gate_code=None):
        """Generates an airport gate.

        Arguments:
        - ``terminal`` (default ``None``): Optional terminal value; the default or a generated value is used when omitted.
        - ``gate_code`` (default ``None``): Optional gate code value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``gate_id``, ``gate_code``, ``terminal_id``, ``airport_code``, ``status``, ``boarding_bridge``, ``max_aircraft_type``, ``accessible``, ``last_cleaning_at``.

        Example:
        | ${result}= | Generate Gate |
        """
        terminal = terminal or self.generate_terminal()
        code = gate_code or f"{random.choice(['A', 'B', 'C', 'D', 'E'])}{random.randint(1, 99)}"
        return {
            "gate_id": f"gate_{secrets.token_hex(4)}",
            "gate_code": code,
            "terminal_id": terminal.get("terminal_id"),
            "airport_code": terminal.get("airport_code"),
            "status": random.choice(self.GATE_STATUSES),
            "boarding_bridge": random.choice([True, True, False]),
            "max_aircraft_type": random.choice(self.AIRCRAFT_TYPES),
            "accessible": random.choice([True, True, False]),
            "last_cleaning_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 240))),
        }

    @keyword("Generate Aircraft")
    def generate_aircraft(self, airline=None, aircraft_type=None):
        """Generates an aircraft tail record.

        Arguments:
        - ``airline`` (default ``None``): Optional airline value; the default or a generated value is used when omitted.
        - ``aircraft_type`` (default ``None``): Optional aircraft type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``aircraft_id``, ``registration``, ``airline_code``, ``airline_name``, ``aircraft_type``, ``manufacturer``, ``seats``, ``age_years``, ``status``.

        Example:
        | ${result}= | Generate Aircraft |
        """
        if airline:
            code, name = airline
        else:
            code, name = random.choice(self.AIRLINES)
        aircraft_type = aircraft_type or random.choice(self.AIRCRAFT_TYPES)
        return {
            "aircraft_id": f"acf_{secrets.token_hex(4)}",
            "registration": f"HZ-{secrets.token_hex(2).upper()}",
            "airline_code": code,
            "airline_name": name,
            "aircraft_type": aircraft_type,
            "manufacturer": "Boeing" if aircraft_type.startswith("B") else "Airbus",
            "seats": random.choice([120, 150, 180, 220, 300, 350]),
            "age_years": round(random.uniform(0.5, 22), 1),
            "status": random.choice(["active", "active", "active", "maintenance", "AOG", "retired"]),
        }

    @keyword("Generate Turnaround")
    def generate_turnaround(self, gate=None, aircraft=None, status=None):
        """Generates an aircraft turnaround (arrival-departure) record.

        Arguments:
        - ``gate`` (default ``None``): Optional gate value; the default or a generated value is used when omitted.
        - ``aircraft`` (default ``None``): Optional aircraft value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``turnaround_id``, ``flight_number``, ``aircraft_id``, ``gate_id``, ``gate_code``, ``origin``, ``destination``, ``scheduled_time``, ``actual_time``, ``delay_minutes``, ``status``, ``passengers``, ``crew_count``, ``baggage_count``, ``code``, ``name``.

        Example:
        | ${result}= | Generate Turnaround |
        """
        gate = gate or self.generate_gate()
        aircraft = aircraft or self.generate_aircraft()
        origin_code, origin_name, _ = random.choice(self.AIRPORTS)
        destination_code, destination_name, _ = random.choice([a for a in self.AIRPORTS if a[0] != gate.get("airport_code", "RUH")])
        scheduled = self._now() + timedelta(days=random.randint(-2, 2), hours=random.randint(0, 12))
        status = status or random.choice(self.TURNAROUND_STATUSES)
        delay = random.randint(0, 120) if status == "delayed" else 0
        return {
            "turnaround_id": f"trn_{secrets.token_hex(5)}",
            "flight_number": f"{aircraft.get('airline_code', random.choice(['SV', 'XY', 'F3']))}{random.randint(100, 9999)}",
            "aircraft_id": aircraft.get("aircraft_id"),
            "gate_id": gate.get("gate_id"),
            "gate_code": gate.get("gate_code"),
            "origin": {"code": origin_code, "name": origin_name},
            "destination": {"code": destination_code, "name": destination_name},
            "scheduled_time": self._iso(scheduled),
            "actual_time": self._iso(scheduled + timedelta(minutes=delay)),
            "delay_minutes": delay,
            "status": status,
            "passengers": random.randint(30, int(aircraft.get("seats", 180))),
            "crew_count": random.randint(4, 14),
            "baggage_count": random.randint(20, 450),
        }

    @keyword("Generate Boarding Pass")
    def generate_boarding_pass(self, turnaround=None, seat_number=None):
        """Generates a boarding pass.

        Arguments:
        - ``turnaround`` (default ``None``): Optional turnaround value; the default or a generated value is used when omitted.
        - ``seat_number`` (default ``None``): Optional seat number value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``boarding_pass_id``, ``passenger_name``, ``booking_reference``, ``flight_number``, ``origin``, ``destination``, ``gate``, ``seat``, ``cabin_class``, ``boarding_group``, ``boarding_time``, ``sequence_number``, ``status``.

        Example:
        | ${result}= | Generate Boarding Pass |
        """
        turnaround = turnaround or self.generate_turnaround()
        letter = random.choice("ABCDEF")
        seat = seat_number or f"{random.choice([12, 18, 24, 30, 36])}{letter}"
        return {
            "boarding_pass_id": f"bp_{secrets.token_hex(5)}",
            "passenger_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
            "booking_reference": f"{secrets.token_hex(3).upper()}",
            "flight_number": turnaround.get("flight_number"),
            "origin": turnaround.get("origin"),
            "destination": turnaround.get("destination"),
            "gate": turnaround.get("gate_code"),
            "seat": seat,
            "cabin_class": random.choice(["Economy", "Economy", "Premium Economy", "Business", "First"]),
            "boarding_group": random.choice(self.BOARDING_GROUPS),
            "boarding_time": self._iso(self._now() + timedelta(minutes=random.randint(20, 90))),
            "sequence_number": random.randint(1, 220),
            "status": random.choice(["issued", "issued", "checked_in", "boarded", "void"]),
        }

    @keyword("Generate Baggage Tag")
    def generate_baggage_tag(self, boarding_pass=None, weight_kg=None):
        """Generates a baggage tag record.

        Arguments:
        - ``boarding_pass`` (default ``None``): Optional boarding pass value; the default or a generated value is used when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.

        Returns:
        Dictionary with keys: ``bag_tag_id``, ``tag_number``, ``boarding_pass_id``, ``passenger_name``, ``flight_number``, ``destination``, ``weight_kg``, ``pieces``, ``type``, ``status``, ``security_screened``, ``tagged_at``.

        Example:
        | ${result}= | Generate Baggage Tag |
        """
        boarding_pass = boarding_pass or self.generate_boarding_pass()
        weight = round(float(weight_kg), 1) if weight_kg is not None else round(random.uniform(7, 32), 1)
        return {
            "bag_tag_id": f"bag_{secrets.token_hex(5)}",
            "tag_number": f"{boarding_pass.get('airline_code', 'SV')}{random.randint(1000000, 9999999)}",
            "boarding_pass_id": boarding_pass.get("boarding_pass_id"),
            "passenger_name": boarding_pass.get("passenger_name"),
            "flight_number": boarding_pass.get("flight_number"),
            "destination": boarding_pass.get("destination"),
            "weight_kg": weight,
            "pieces": random.randint(1, 3),
            "type": random.choice(["checked", "cabin", "oversized", "fragile"]),
            "status": random.choice(["checked_in", "loaded", "in_transit", "arrived", "delayed", "lost"]),
            "security_screened": random.choice([True, True, True, False]),
            "tagged_at": self._iso(self._now()),
        }

    @keyword("Generate Security Queue")
    def generate_security_queue(self, terminal=None, queue_zone=None):
        """Generates a security/queue-wait snapshot.

        Arguments:
        - ``terminal`` (default ``None``): Optional terminal value; the default or a generated value is used when omitted.
        - ``queue_zone`` (default ``None``): Optional queue zone value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``queue_id``, ``terminal_id``, ``airport_code``, ``zone``, ``waiting_passengers``, ``open_lanes``, ``avg_wait_minutes``, ``sla_minutes``, ``sla_breached``, ``service_level``, ``captured_at``.

        Example:
        | ${result}= | Generate Security Queue |
        """
        terminal = terminal or self.generate_terminal()
        waiting = random.randint(0, 250)
        lanes = random.randint(1, 12)
        avg_wait = round(waiting / max(1, lanes) * random.uniform(0.4, 1.2), 1)
        return {
            "queue_id": f"que_{secrets.token_hex(4)}",
            "terminal_id": terminal.get("terminal_id"),
            "airport_code": terminal.get("airport_code"),
            "zone": queue_zone or random.choice(self.SECURITY_ZONES),
            "waiting_passengers": waiting,
            "open_lanes": lanes,
            "avg_wait_minutes": avg_wait,
            "sla_minutes": random.choice([10, 15, 20, 30]),
            "sla_breached": avg_wait > 30,
            "service_level": random.choice(["normal", "busy", "critical"]),
            "captured_at": self._iso(self._now()),
        }
