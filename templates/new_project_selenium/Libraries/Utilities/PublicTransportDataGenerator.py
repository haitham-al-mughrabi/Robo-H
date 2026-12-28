import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PublicTransportDataGenerator:
    """
    Robot Framework library for public-transport test data: transit routes,
    stops, vehicles, trips, fare transactions and delay incidents.

    Examples:
    | ${route}= | Generate Transit Route |
    | ${trip}= | Generate Transit Trip | route=${route} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MODES = ["Bus", "Metro", "BRT", "Tram", "Ferry"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]
    DELAY_REASONS = ["Traffic", "Weather", "Mechanical", "Crew", "Accident", "Roadworks", "Security"]
    PASSENGER_TYPES = ["Adult", "Student", "Senior", "Child", "Disability"]
    TICKET_TYPES = ["Single", "Day Pass", "Weekly", "Monthly", "Annual"]
    PAYMENT_METHODS = ["card", "mada", "apple_pay", "stc_pay", "cash", "wallet"]
    ROUTE_NAMES = {
        "Bus": ["City Loop", "Airport Express", "Corniche Line", "Olaya Line", "Industrial Line"],
        "Metro": ["Blue Line", "Red Line", "Green Line", "Orange Line", "Yellow Line"],
        "BRT": ["BRT North", "BRT South", "BRT East"],
        "Tram": ["Tram Line 1", "Tram Line 2"],
        "Ferry": ["Coastal Ferry", "Island Route"],
    }

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Transport Modes")
    def get_transport_modes(self):
        """Returns supported public-transport modes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Transport Modes |
        """
        return list(self.MODES)

    @keyword("Generate Transit Route")
    def generate_transit_route(self, mode=None, city=None, code=None, stop_count=None):
        """Generates a transit route with stop list and service frequency.

        Arguments:
        - ``mode`` (default ``None``): Optional mode value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``code`` (default ``None``): Optional code value; the default or a generated value is used when omitted.
        - ``stop_count`` (default ``None``): Optional number of stop items; randomized when omitted.

        Returns:
        Dictionary with keys: ``route_id``, ``code``, ``name``, ``mode``, ``city``, ``direction``, ``stops``, ``stop_count``, ``distance_km``, ``frequency_minutes``, ``start_time``, ``end_time``, ``status``.

        Example:
        | ${result}= | Generate Transit Route |
        """
        mode = mode or random.choice(self.MODES)
        if mode not in self.MODES:
            raise ValueError(f"Unsupported mode '{mode}'")
        city = city or random.choice(self.CITIES)
        count = int(stop_count) if stop_count is not None else random.randint(4, 18)
        stops = []
        for index in range(count):
            stops.append(
                {
                    "stop_id": f"stop_{secrets.token_hex(3)}",
                    "name": f"{city} {random.choice(['Station', 'Stop', 'Terminal', 'Square'])} {index + 1}",
                    "sequence": index + 1,
                    "lat": round(random.uniform(24.5, 25.0), 5),
                    "lon": round(random.uniform(46.5, 47.0), 5),
                }
            )
        return {
            "route_id": f"rt_{secrets.token_hex(4)}",
            "code": code or f"{mode[:2].upper()}{random.randint(1, 199)}",
            "name": f"{city} {random.choice(self.ROUTE_NAMES.get(mode, ['Line']))}",
            "mode": mode,
            "city": city,
            "direction": random.choice(["outbound", "inbound"]),
            "stops": stops,
            "stop_count": count,
            "distance_km": round(random.uniform(2, 80), 1),
            "frequency_minutes": random.choice([5, 10, 15, 20, 30, 60]),
            "start_time": random.choice(["05:00", "05:30", "06:00"]),
            "end_time": random.choice(["22:00", "23:00", "23:59", "00:00"]),
            "status": random.choice(["active", "active", "active", "suspended", "planned"]),
        }

    @keyword("Generate Transit Stop")
    def generate_transit_stop(self, route=None, name=None):
        """Generates an individual transit stop.

        Arguments:
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.

        Returns:
        Dictionary with keys: ``stop_id``, ``name``, ``route_id``, ``city``, ``lat``, ``lon``, ``shelter``, ``accessible``, ``ticket_machine``, ``status``.

        Example:
        | ${result}= | Generate Transit Stop |
        """
        route = route or self.generate_transit_route()
        return {
            "stop_id": f"stop_{secrets.token_hex(3)}",
            "name": name or f"{route.get('city', 'Riyadh')} Station {random.randint(1, 99)}",
            "route_id": route.get("route_id"),
            "city": route.get("city"),
            "lat": round(random.uniform(24.5, 25.0), 5),
            "lon": round(random.uniform(46.5, 47.0), 5),
            "shelter": random.choice([True, False]),
            "accessible": random.choice([True, True, False]),
            "ticket_machine": random.choice([True, False]),
            "status": random.choice(["open", "open", "open", "closed"]),
        }

    @keyword("Generate Transit Vehicle")
    def generate_transit_vehicle(self, mode=None, route=None):
        """Generates a transit vehicle assigned to a mode/route.

        Arguments:
        - ``mode`` (default ``None``): Optional mode value; the default or a generated value is used when omitted.
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``vehicle_id``, ``fleet_number``, ``mode``, ``route_id``, ``capacity``, ``manufacturer``, ``model``, ``year``, ``fuel_type``, ``accessible``, ``status``.

        Example:
        | ${result}= | Generate Transit Vehicle |
        """
        route = route or self.generate_transit_route()
        mode = mode or route.get("mode", random.choice(self.MODES))
        return {
            "vehicle_id": f"veh_{secrets.token_hex(4)}",
            "fleet_number": f"{mode[:1].upper()}{random.randint(1000, 9999)}",
            "mode": mode,
            "route_id": route.get("route_id"),
            "capacity": random.choice([20, 40, 60, 120, 250, 500]),
            "manufacturer": random.choice(["Mercedes", "Volvo", "Scania", "Alstom", "Siemens", "BYD"]),
            "model": f"Model {random.randint(1, 20)}",
            "year": random.randint(2015, 2026),
            "fuel_type": "Electric" if random.random() < 0.35 else random.choice(["Diesel", "Hybrid", "CNG"]),
            "accessible": random.choice([True, True, False]),
            "status": random.choice(["in_service", "in_service", "in_service", "maintenance", "out_of_service"]),
        }

    @keyword("Generate Transit Trip")
    def generate_transit_trip(self, route=None, vehicle=None, stop=None, delay_minutes=None):
        """Generates a scheduled/actual trip with delay and occupancy.

        Arguments:
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.
        - ``vehicle`` (default ``None``): Optional training vehicle dictionary used to link fields.
        - ``stop`` (default ``None``): Optional stop value; the default or a generated value is used when omitted.
        - ``delay_minutes`` (default ``None``): Optional duration/value for delay minutes; generated when omitted.

        Returns:
        Dictionary with keys: ``trip_id``, ``route_id``, ``vehicle_id``, ``stop_id``, ``stop_name``, ``scheduled_at``, ``actual_at``, ``delay_minutes``, ``occupancy``, ``occupancy_percent``, ``capacity``, ``passengers_boarded``, ``passengers_alighted``, ``status``.

        Example:
        | ${result}= | Generate Transit Trip |
        """
        route = route or self.generate_transit_route()
        vehicle = vehicle or self.generate_transit_vehicle(route=route)
        stops = route.get("stops", [])
        stop = stop or (random.choice(stops) if stops else self.generate_transit_stop(route))
        delay = int(delay_minutes) if delay_minutes is not None else random.choice([0, 0, 0, 2, 5, 10, 20])
        scheduled = self._now() - timedelta(minutes=random.randint(0, 240))
        actual = scheduled + timedelta(minutes=delay)
        capacity = int(vehicle.get("capacity", 60))
        occupancy = random.randint(0, capacity)
        return {
            "trip_id": f"trp_{secrets.token_hex(5)}",
            "route_id": route.get("route_id"),
            "vehicle_id": vehicle.get("vehicle_id"),
            "stop_id": stop.get("stop_id"),
            "stop_name": stop.get("name"),
            "scheduled_at": self._iso(scheduled),
            "actual_at": self._iso(actual),
            "delay_minutes": delay,
            "occupancy": occupancy,
            "occupancy_percent": round(occupancy / capacity * 100, 1) if capacity else 0.0,
            "capacity": capacity,
            "passengers_boarded": random.randint(0, capacity),
            "passengers_alighted": random.randint(0, capacity),
            "status": random.choice(["completed", "completed", "in_transit", "cancelled"]),
        }

    @keyword("Generate Passenger Trip")
    def generate_passenger_trip(self, trip=None, passenger_type=None, ticket_type=None):
        """Generates a passenger travel/fare record.

        Arguments:
        - ``trip`` (default ``None``): Optional trip dictionary used to link vessel and dates.
        - ``passenger_type`` (default ``None``): Optional passenger type override; a realistic value is chosen when omitted.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``passenger_trip_id``, ``trip_id``, ``route_id``, ``passenger_type``, ``ticket_type``, ``fare``, ``currency``, ``payment_method``, ``boarded_at``, ``status``.

        Example:
        | ${result}= | Generate Passenger Trip |
        """
        trip = trip or self.generate_transit_trip()
        passenger_type = passenger_type or random.choice(self.PASSENGER_TYPES)
        ticket_type = ticket_type or random.choice(self.TICKET_TYPES)
        base_fare = random.choice([2.0, 3.0, 4.0, 5.0])
        discount = {"Student": 0.5, "Senior": 0.5, "Child": 0.0, "Disability": 0.0}.get(passenger_type, 1.0)
        if passenger_type == "Child":
            fare = 0.0
        else:
            fare = round(base_fare * discount, 2)
        return {
            "passenger_trip_id": f"ptp_{secrets.token_hex(5)}",
            "trip_id": trip.get("trip_id"),
            "route_id": trip.get("route_id"),
            "passenger_type": passenger_type,
            "ticket_type": ticket_type,
            "fare": fare,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "boarded_at": self._iso(self._now()),
            "status": random.choice(["completed", "completed", "active", "cancelled"]),
        }

    @keyword("Generate Delay Incident")
    def generate_delay_incident(self, route=None, trip=None, reason=None):
        """Generates a transit delay incident report.

        Arguments:
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.
        - ``trip`` (default ``None``): Optional trip dictionary used to link vessel and dates.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``route_id``, ``trip_id``, ``mode``, ``reason``, ``delay_minutes``, ``reported_at``, ``resolved_at``, ``affected_passengers``, ``severity``, ``status``.

        Example:
        | ${result}= | Generate Delay Incident |
        """
        route = route or self.generate_transit_route()
        trip = trip or self.generate_transit_trip(route=route)
        delay = random.randint(3, 90)
        return {
            "incident_id": f"dly_{secrets.token_hex(4)}",
            "route_id": route.get("route_id"),
            "trip_id": trip.get("trip_id"),
            "mode": route.get("mode"),
            "reason": reason or random.choice(self.DELAY_REASONS),
            "delay_minutes": delay,
            "reported_at": self._iso(self._now()),
            "resolved_at": self._iso(self._now() + timedelta(minutes=delay + 15)),
            "affected_passengers": random.randint(5, 500),
            "severity": "high" if delay >= 30 else ("medium" if delay >= 10 else "low"),
            "status": random.choice(["resolved", "resolved", "open", "monitoring"]),
        }
