import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class RailwayDataGenerator:
    """
    Robot Framework library for railway test data: stations, routes, train
    services, tickets, delay reports and maintenance work orders.

    Examples:
    | ${route}= | Generate Train Route |
    | ${service}= | Generate Train Service | route=${route} |
    | ${ticket}= | Generate Rail Ticket | service=${service} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    STATIONS = [
        ("الرياض", "Riyadh", "RYD"), ("جدة", "Jeddah", "JED"), ("الدمام", "Dammam", "DMM"),
        ("المدينة المنورة", "Madinah", "MED"), ("مكة المكرمة", "Makkah", "MAK"), ("الهفوف", "Hofuf", "HOF"),
        ("بريدة", "Buraidah", "BRD"), ("حائل", "Hail", "HAL"), ("تبوك", "Tabuk", "TBK"),
        ("أبها", "Abha", "ABH"), ("الجوف", "Al Jouf", "AJF"), ("ينبع", "Yanbu", "YNB"),
    ]
    TRAIN_TYPES = [
        ("قطار سريع", "High-Speed"), ("قطار ركاب", "Passenger"), ("قطار شحن", "Freight"),
        ("قطار ليلي", "Night Train"), ("قطار إقليمي", "Regional"), ("قطار فاخر", "Luxury"),
    ]
    CLASSES = [("درجة اقتصادية", "Economy"), ("درجة الأعمال", "Business"), ("الدرجة الأولى", "First Class"), ("درجة النوم", "Sleeper")]
    SERVICE_STATUSES = ["scheduled", "scheduled", "boarding", "departed", "delayed", "cancelled", "arrived"]
    TICKET_STATUSES = ["booked", "booked", "confirmed", "checked_in", "cancelled", "refunded", "used"]
    WORK_TYPES = ["Inspection", "Brake Maintenance", "HVAC Service", "Wheel Replacement", "Electrical Repair", "Engine Overhaul", "Cleaning"]
    PRIORITIES = ["low", "normal", "normal", "high", "critical"]
    DELAY_REASONS = ["Signal fault", "Track maintenance", "Weather conditions", "Mechanical issue", "Passenger incident", "Crew shortage", "Level crossing incident"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Railway Stations")
    def get_railway_stations(self):
        """Returns supported railway stations with Arabic and English names.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``name_ar``, ``name_en``, ``code``.

        Example:
        | ${values}= | Get Railway Stations |
        """
        return [{"name_ar": a, "name_en": b, "code": c} for a, b, c in self.STATIONS]

    @keyword("Get Train Types")
    def get_train_types(self):
        """Returns supported train types.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``name_ar``, ``name_en``.

        Example:
        | ${values}= | Get Train Types |
        """
        return [{"name_ar": a, "name_en": b} for a, b in self.TRAIN_TYPES]

    @keyword("Generate Railway Station")
    def generate_railway_station(self, city=None, station_type=None, status=None):
        """Generates a railway station record with platforms and coordinates.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``station_type`` (default ``None``): Optional station type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``station_id``, ``code``, ``name_ar``, ``name_en``, ``city``, ``city_en``, ``station_type``, ``platform_count``, ``track_count``, ``lines_served``, ``has_ticket_office``, ``has_parking``, ``has_lounge``, ``latitude``, ``longitude``, ``status``, ``opened_year``.

        Example:
        | ${result}= | Generate Railway Station |
        """
        if city:
            match = next((s for s in self.STATIONS if city in (s[0], s[1], s[2])), None)
            station = match or (city, city, str(city)[:3].upper())
        else:
            station = random.choice(self.STATIONS)
        return {
            "station_id": f"stn_{secrets.token_hex(4)}",
            "code": station[2],
            "name_ar": f"محطة {station[0]}",
            "name_en": f"{station[1]} Station",
            "city": station[0],
            "city_en": station[1],
            "station_type": station_type or random.choice(["Terminal", "Through", "Junction", "Freight Yard", "Depot"]),
            "platform_count": random.randint(1, 12),
            "track_count": random.randint(2, 16),
            "lines_served": random.sample(["North-South", "East-West", "Haramain", "Coastal", "Freight Line", "Regional"], k=random.randint(1, 3)),
            "has_ticket_office": random.choice([True, True, False]),
            "has_parking": random.choice([True, True, False]),
            "has_lounge": random.choice([True, False]),
            "latitude": round(random.uniform(16.0, 32.0), 5),
            "longitude": round(random.uniform(35.0, 55.0), 5),
            "status": status or random.choice(["operational", "operational", "operational", "maintenance", "closed"]),
            "opened_year": random.randint(1955, 2025),
        }

    @keyword("Generate Train Route")
    def generate_train_route(self, origin=None, destination=None, stops_count=None, train_type=None):
        """Generates a train route with ordered station stops, distances and timings.

        Arguments:
        - ``origin`` (default ``None``): Optional origin value; the default or a generated value is used when omitted.
        - ``destination`` (default ``None``): Optional destination value; the default or a generated value is used when omitted.
        - ``stops_count`` (default ``None``): Optional number of stops items; randomized when omitted.
        - ``train_type`` (default ``None``): Optional train type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``route_id``, ``route_code``, ``origin``, ``origin_en``, ``destination``, ``destination_en``, ``stops``, ``stops_count``, ``distance_km``, ``duration_minutes``, ``train_type``, ``train_type_en``, ``status``.

        Example:
        | ${result}= | Generate Train Route |
        """
        if origin:
            origin_station = next((s for s in self.STATIONS if origin in (s[0], s[1], s[2])), None) or (origin, origin, str(origin)[:3].upper())
        else:
            origin_station = random.choice(self.STATIONS)
        others = [s for s in self.STATIONS if s != origin_station]
        if destination:
            destination_station = next((s for s in others if destination in (s[0], s[1], s[2])), None) or (destination, destination, str(destination)[:3].upper())
        else:
            destination_station = random.choice(others)
        middle_pool = [s for s in self.STATIONS if s not in (origin_station, destination_station)]
        count = int(stops_count) if stops_count is not None else random.randint(0, 4)
        middle = random.sample(middle_pool, k=min(count, len(middle_pool)))
        sequence = [origin_station] + middle + [destination_station]
        if train_type:
            found = next((t for t in self.TRAIN_TYPES if train_type in t), None)
            type_ar, type_en = found if found else (train_type, train_type)
        else:
            type_ar, type_en = random.choice(self.TRAIN_TYPES)
        current_time = self._now() + timedelta(hours=random.randint(1, 12))
        cumulative_km = 0.0
        stops = []
        for index, station in enumerate(sequence):
            if index > 0:
                leg = random.randint(60, 450)
                cumulative_km += leg
                current_time += timedelta(minutes=int(leg / random.uniform(70, 140) * 60))
            arrival = current_time
            dwell = random.randint(2, 10) if 0 < index < len(sequence) - 1 else 0
            departure = arrival + timedelta(minutes=dwell)
            stops.append({
                "sequence": index + 1,
                "station_code": station[2],
                "station_name_ar": station[0],
                "station_name_en": station[1],
                "distance_km": round(cumulative_km, 1),
                "arrival_time": self._iso(arrival),
                "departure_time": self._iso(departure),
                "dwell_minutes": dwell,
                "platform": random.randint(1, 8),
            })
            current_time = departure
        return {
            "route_id": f"rte_{secrets.token_hex(4)}",
            "route_code": f"RT-{origin_station[2]}-{destination_station[2]}-{random.randint(10, 99)}",
            "origin": origin_station[0],
            "origin_en": origin_station[1],
            "destination": destination_station[0],
            "destination_en": destination_station[1],
            "stops": stops,
            "stops_count": len(stops),
            "distance_km": round(cumulative_km, 1),
            "duration_minutes": int((current_time - self._now()).total_seconds() // 60),
            "train_type": type_ar,
            "train_type_en": type_en,
            "status": random.choice(["active", "active", "active", "suspended"]),
        }

    @keyword("Generate Train Service")
    def generate_train_service(self, route=None, train_type=None, status=None):
        """Generates a scheduled train service with departure, arrival and fares.

        Arguments:
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.
        - ``train_type`` (default ``None``): Optional train type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``service_id``, ``train_number``, ``route_id``, ``route_code``, ``origin``, ``origin_en``, ``destination``, ``destination_en``, ``train_type``, ``train_type_en``, ``departure_at``, ``arrival_at``, ``duration_minutes``, ``days_of_operation``, ``coaches``, ``capacity``, ``base_price``, ``currency``, ``status``, ``delay_minutes``.

        Example:
        | ${result}= | Generate Train Service |
        """
        route = route or self.generate_train_route()
        if train_type:
            found = next((t for t in self.TRAIN_TYPES if train_type in t), None)
            type_ar, type_en = found if found else train_type
        else:
            type_ar, type_en = route.get("train_type", self.TRAIN_TYPES[0][0]), route.get("train_type_en", self.TRAIN_TYPES[0][1])
        departure = self._now() + timedelta(hours=random.randint(1, 48))
        duration = int(route.get("duration_minutes", random.randint(90, 600)))
        arrival = departure + timedelta(minutes=duration)
        price = round(random.uniform(35, 450), 2)
        return {
            "service_id": f"svc_{secrets.token_hex(4)}",
            "train_number": f"{random.choice(['H', 'R', 'F', 'N'])}{random.randint(1000, 9999)}",
            "route_id": route.get("route_id"),
            "route_code": route.get("route_code"),
            "origin": route.get("origin"),
            "origin_en": route.get("origin_en"),
            "destination": route.get("destination"),
            "destination_en": route.get("destination_en"),
            "train_type": type_ar,
            "train_type_en": type_en,
            "departure_at": self._iso(departure),
            "arrival_at": self._iso(arrival),
            "duration_minutes": duration,
            "days_of_operation": random.sample(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], k=random.randint(3, 7)),
            "coaches": random.randint(3, 12),
            "capacity": random.randint(250, 1300),
            "base_price": price,
            "currency": "SAR",
            "status": status or random.choice(self.SERVICE_STATUSES),
            "delay_minutes": random.choice([0, 0, 0, 5, 10, 25, 60]),
        }

    @keyword("Generate Rail Ticket")
    def generate_rail_ticket(self, service=None, passenger=None, class_type=None, status=None):
        """Generates a rail e-ticket with coach/seat, fare and QR reference.

        Arguments:
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``passenger`` (default ``None``): Optional passenger value; the default or a generated value is used when omitted.
        - ``class_type`` (default ``None``): Optional class type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``pnr``, ``qr_reference``, ``service_id``, ``train_number``, ``origin``, ``destination``, ``departure_at``, ``arrival_at``, ``passenger``, ``class``, ``class_en``, ``coach``, ``seat``, ``fare``, ``tax``, ``total``, ``currency``, ``status``, ``booked_at``, ``luggage_allowance_kg``, ``seat_class``.

        Example:
        | ${result}= | Generate Rail Ticket |
        """
        service = service or self.generate_train_service()
        class_ar, class_en = random.choice(self.CLASSES)
        if class_type:
            found = next((c for c in self.CLASSES if class_type in c), None)
            class_ar, class_en = found if found else (class_type, class_type)
        base = float(service.get("base_price", 100))
        multiplier = {"Economy": 1.0, "Business": 1.6, "First Class": 2.2, "Sleeper": 2.8}.get(class_en, 1.0)
        fare = round(base * multiplier, 2)
        passenger = passenger or {
            "name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "id_number": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
        }
        return {
            "ticket_id": f"tkt_{secrets.token_hex(5)}",
            "pnr": f"{secrets.token_hex(3).upper()}",
            "qr_reference": f"QR-{secrets.token_hex(6).upper()}",
            "service_id": service.get("service_id"),
            "train_number": service.get("train_number"),
            "origin": service.get("origin"),
            "destination": service.get("destination"),
            "departure_at": service.get("departure_at"),
            "arrival_at": service.get("arrival_at"),
            "passenger": passenger,
            "class": class_ar,
            "class_en": class_en,
            "coach": str(random.randint(1, 12)),
            "seat": f"{random.randint(1, 60)}{random.choice(['A', 'B', 'C', 'D'])}",
            "fare": fare,
            "tax": round(fare * 0.15, 2),
            "total": round(fare * 1.15, 2),
            "currency": "SAR",
            "status": status or random.choice(self.TICKET_STATUSES),
            "booked_at": self._iso(self._now() - timedelta(minutes=random.randint(1, 10000))),
            "luggage_allowance_kg": random.choice([25, 30, 40, 50]),
            "seat_class": class_en,
        }

    @keyword("Generate Train Delay Report")
    def generate_train_delay_report(self, service=None, delay_minutes=None, reason=None):
        """Generates a train delay report with reason and revised arrival time.

        Arguments:
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``delay_minutes`` (default ``None``): Optional duration/value for delay minutes; generated when omitted.
        - ``reason`` (default ``None``): Optional reason value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delay_id``, ``service_id``, ``train_number``, ``route``, ``delay_minutes``, ``reason``, ``reported_at``, ``revised_arrival_at``, ``station_reported``, ``status``, ``compensation_eligible``, ``compensation_amount``, ``currency``, ``reported_by``.

        Example:
        | ${result}= | Generate Train Delay Report |
        """
        service = service or self.generate_train_service()
        minutes = int(delay_minutes) if delay_minutes is not None else random.choice([5, 10, 15, 25, 40, 75, 120])
        reason = reason or random.choice(self.DELAY_REASONS)
        reported = self._now()
        return {
            "delay_id": f"dly_{secrets.token_hex(4)}",
            "service_id": service.get("service_id"),
            "train_number": service.get("train_number"),
            "route": f"{service.get('origin', 'Riyadh')} -> {service.get('destination', 'Dammam')}",
            "delay_minutes": minutes,
            "reason": reason,
            "reported_at": self._iso(reported),
            "revised_arrival_at": self._iso(reported + timedelta(minutes=minutes)),
            "station_reported": random.choice(self.STATIONS)[0],
            "status": random.choice(["open", "investigating", "resolved", "resolved"]),
            "compensation_eligible": minutes >= 60,
            "compensation_amount": round(random.uniform(20, 150), 2) if minutes >= 60 else 0.0,
            "currency": "SAR",
            "reported_by": random.choice(["Conductor", "Station Master", "Control Center", "Passenger App"]),
        }

    @keyword("Generate Train Maintenance Work Order")
    def generate_train_maintenance_work_order(self, train_number=None, work_type=None, priority=None):
        """Generates a depot maintenance work order with schedule and parts.

        Arguments:
        - ``train_number`` (default ``None``): Optional train number value; the default or a generated value is used when omitted.
        - ``work_type`` (default ``None``): Optional work type override; a realistic value is chosen when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``work_order_id``, ``order_number``, ``train_number``, ``work_type``, ``description``, ``priority``, ``assignee``, ``team``, ``scheduled_start``, ``scheduled_end``, ``estimated_hours``, ``parts``, ``parts_cost``, ``labor_cost``, ``currency``, ``status``, ``created_at``, ``safety_permit_required``.

        Example:
        | ${result}= | Generate Train Maintenance Work Order |
        """
        start = self._now() + timedelta(days=random.randint(0, 7), hours=random.randint(1, 12))
        duration = random.randint(60, 480)
        work_type = work_type or random.choice(self.WORK_TYPES)
        if priority:
            priority_value = priority
        else:
            priority_value = random.choice(self.PRIORITIES)
        return {
            "work_order_id": f"mwo_{secrets.token_hex(5)}",
            "order_number": f"WO-{random.randint(100000, 999999)}",
            "train_number": train_number or f"{random.choice(['H', 'R', 'F', 'N'])}{random.randint(1000, 9999)}",
            "work_type": work_type,
            "description": f"{work_type} performed at {random.choice(['Riyadh Depot', 'Dammam Depot', 'Jeddah Depot', 'Madinah Depot'])}",
            "priority": priority_value,
            "assignee": f"tech_{secrets.token_hex(3)}",
            "team": random.choice(["Alpha", "Bravo", "Charlie", "Delta"]),
            "scheduled_start": self._iso(start),
            "scheduled_end": self._iso(start + timedelta(minutes=duration)),
            "estimated_hours": round(duration / 60.0, 1),
            "parts": random.sample(["Brake pads", "Wheels", "Filters", "Bearings", "Relays", "Seals", "HVAC compressor"], k=random.randint(0, 4)),
            "parts_cost": round(random.uniform(0, 25000), 2),
            "labor_cost": round(duration / 60.0 * random.uniform(80, 250), 2),
            "currency": "SAR",
            "status": random.choice(["planned", "planned", "in_progress", "completed", "on_hold"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 30))),
            "safety_permit_required": random.choice([True, False]),
        }
