import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FacilityDataGenerator:
    """
    Robot Framework library for facility-management test data: buildings,
    floors, rooms, bookings, maintenance tickets and inspections.

    Examples:
    | ${building}= | Generate Building |
    | ${room}= | Generate Room | building=${building} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BUILDING_TYPES = ["Office", "Residential", "Warehouse", "Retail", "Mixed-Use", "Industrial"]
    ROOM_TYPES = ["Office", "Meeting Room", "Conference Hall", "Training Room", "Storage", "Lobby", "Cafeteria"]
    ROOM_STATUSES = ["available", "available", "occupied", "maintenance"]
    TICKET_CATEGORIES = ["HVAC", "Electrical", "Plumbing", "Cleaning", "Elevator", "IT", "Structural", "Security"]
    TICKET_PRIORITIES = ["low", "medium", "medium", "high", "urgent"]
    TICKET_STATUSES = ["open", "assigned", "in_progress", "resolved", "closed"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]
    INSPECTION_RESULTS = ["pass", "pass", "pass", "conditional", "fail"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Building Types")
    def get_building_types(self):
        """Returns supported building types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Building Types |
        """
        return list(self.BUILDING_TYPES)

    @keyword("Get Ticket Categories")
    def get_ticket_categories(self):
        """Returns supported maintenance ticket categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ticket Categories |
        """
        return list(self.TICKET_CATEGORIES)

    @keyword("Generate Building")
    def generate_building(self, name=None, building_type=None, city=None):
        """Generates a building/facility profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``building_type`` (default ``None``): Optional building type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``building_id``, ``name``, ``building_type``, ``address``, ``city``, ``floors``, ``total_area_sqm``, ``year_built``, ``manager``, ``status``.

        Example:
        | ${result}= | Generate Building |
        """
        building_type = building_type or random.choice(self.BUILDING_TYPES)
        if building_type not in self.BUILDING_TYPES:
            raise ValueError(f"Unsupported building_type '{building_type}'")
        city = city or random.choice(self.CITIES)
        return {
            "building_id": f"bld_{secrets.token_hex(4)}",
            "name": name or f"{random.choice(['Al Olaya', 'King Fahd', 'Al Malqa', 'Corniche', 'Al Yasmin'])} {building_type} Tower",
            "building_type": building_type,
            "address": f"{random.choice(['King Fahd Rd', 'Tahlia St', 'Al Olaya St', 'Prince Sultan St'])} {random.randint(1, 999)}",
            "city": city,
            "floors": random.randint(2, 40),
            "total_area_sqm": round(random.uniform(500, 45000), 1),
            "year_built": random.randint(1995, 2026),
            "manager": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "status": random.choice(["active", "active", "active", "under_maintenance"]),
        }

    @keyword("Generate Floor")
    def generate_floor(self, building=None, floor_number=None):
        """Generates a building floor record.

        Arguments:
        - ``building`` (default ``None``): Optional building value; the default or a generated value is used when omitted.
        - ``floor_number`` (default ``None``): Optional floor number value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``floor_id``, ``building_id``, ``floor_number``, ``name``, ``area_sqm``, ``room_count``, ``occupancy_percent``.

        Example:
        | ${result}= | Generate Floor |
        """
        building = building or self.generate_building()
        number = int(floor_number) if floor_number is not None else random.randint(1, int(building.get("floors", 10)))
        total_floors = max(1, int(building.get("floors", 10)))
        area = round(float(building.get("total_area_sqm", 5000)) / total_floors, 1)
        return {
            "floor_id": f"flr_{secrets.token_hex(4)}",
            "building_id": building.get("building_id"),
            "floor_number": number,
            "name": f"{'Ground' if number == 0 else 'Floor ' + str(number)}",
            "area_sqm": area,
            "room_count": random.randint(2, 18),
            "occupancy_percent": round(random.uniform(20, 100), 1),
        }

    @keyword("Generate Room")
    def generate_room(self, building=None, floor=None, room_type=None, status=None):
        """Generates a room/space inside a building.

        Arguments:
        - ``building`` (default ``None``): Optional building value; the default or a generated value is used when omitted.
        - ``floor`` (default ``None``): Optional floor value; the default or a generated value is used when omitted.
        - ``room_type`` (default ``None``): Optional room type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``room_id``, ``building_id``, ``floor_id``, ``floor_number``, ``room_number``, ``room_type``, ``capacity``, ``area_sqm``, ``status``, ``assigned_to``, ``equipment``.

        Example:
        | ${result}= | Generate Room |
        """
        building = building or self.generate_building()
        floor = floor or self.generate_floor(building)
        room_type = room_type or random.choice(self.ROOM_TYPES)
        if room_type not in self.ROOM_TYPES:
            raise ValueError(f"Unsupported room_type '{room_type}'")
        return {
            "room_id": f"rm_{secrets.token_hex(4)}",
            "building_id": building.get("building_id"),
            "floor_id": floor.get("floor_id"),
            "floor_number": floor.get("floor_number"),
            "room_number": f"{floor.get('floor_number', 1)}{random.randint(1, 99):02d}",
            "room_type": room_type,
            "capacity": random.choice([4, 8, 12, 20, 50, 100]),
            "area_sqm": round(random.uniform(12, 180), 1),
            "status": status or random.choice(self.ROOM_STATUSES),
            "assigned_to": f"dept_{secrets.token_hex(3)}" if random.random() < 0.5 else None,
            "equipment": random.sample(["Projector", "Whiteboard", "TV", "Video Conference", "Printer", "AC"], k=random.randint(1, 4)),
        }

    @keyword("Generate Space Booking")
    def generate_space_booking(self, room=None, status=None):
        """Generates a room/space booking with consistent time range.

        Arguments:
        - ``room`` (default ``None``): Optional room/space name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``room_id``, ``building_id``, ``room_name``, ``booked_by``, ``title``, ``start_at``, ``end_at``, ``duration_minutes``, ``attendees``, ``status``.

        Example:
        | ${result}= | Generate Space Booking |
        """
        room = room or self.generate_room()
        start = self._now() + timedelta(days=random.randint(0, 14), hours=random.randint(0, 6))
        duration = random.choice([30, 60, 90, 120, 180, 480])
        end = start + timedelta(minutes=duration)
        return {
            "booking_id": f"bkg_{secrets.token_hex(4)}",
            "room_id": room.get("room_id"),
            "building_id": room.get("building_id"),
            "room_name": f"Room {room.get('room_number', '001')}",
            "booked_by": f"emp_{secrets.token_hex(4)}",
            "title": random.choice(["Team Sync", "Client Meeting", "Interview", "Training Session", "Board Review", "Workshop"]),
            "start_at": self._iso(start),
            "end_at": self._iso(end),
            "duration_minutes": duration,
            "attendees": random.randint(2, int(room.get("capacity", 10))),
            "status": status or random.choice(["confirmed", "confirmed", "pending", "cancelled"]),
        }

    @keyword("Generate Maintenance Ticket")
    def generate_maintenance_ticket(self, building=None, room=None, category=None, priority=None):
        """Generates a facility maintenance ticket.

        Arguments:
        - ``building`` (default ``None``): Optional building value; the default or a generated value is used when omitted.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``category`` (default ``None``): Category value override.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``building_id``, ``room_id``, ``category``, ``priority``, ``description``, ``reported_by``, ``assigned_to``, ``status``, ``created_at``, ``due_at``, ``cost``, ``currency``.

        Example:
        | ${result}= | Generate Maintenance Ticket |
        """
        building = building or self.generate_building()
        room = room or self.generate_room(building=building)
        category = category or random.choice(self.TICKET_CATEGORIES)
        if category not in self.TICKET_CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        created = self._now() - timedelta(hours=random.randint(1, 240))
        priority = priority or random.choice(self.TICKET_PRIORITIES)
        sla_hours = {"low": 72, "medium": 24, "high": 8, "urgent": 2}.get(priority, 24)
        return {
            "ticket_id": f"tkt_{secrets.token_hex(5)}",
            "building_id": building.get("building_id"),
            "room_id": room.get("room_id"),
            "category": category,
            "priority": priority,
            "description": f"{category} issue reported in room {room.get('room_number', '001')}",
            "reported_by": f"emp_{secrets.token_hex(3)}",
            "assigned_to": f"tech_{secrets.token_hex(3)}" if random.random() < 0.7 else None,
            "status": random.choice(self.TICKET_STATUSES),
            "created_at": self._iso(created),
            "due_at": self._iso(created + timedelta(hours=sla_hours)),
            "cost": round(random.uniform(50, 2500), 2),
            "currency": "SAR",
        }

    @keyword("Generate Facility Inspection")
    def generate_facility_inspection(self, building=None):
        """Generates a facility inspection with checklist score.

        Arguments:
        - ``building`` (default ``None``): Optional building value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``building_id``, ``inspector``, ``inspection_date``, ``items``, ``score``, ``result``, ``next_inspection_date``.

        Example:
        | ${result}= | Generate Facility Inspection |
        """
        building = building or self.generate_building()
        checklist = ["Fire safety", "Emergency exits", "HVAC operation", "Electrical panels", "Cleanliness", "Accessibility", "Security systems"]
        passed = random.randint(3, len(checklist))
        items = [
            {"item": name, "status": "pass" if index < passed else "fail"}
            for index, name in enumerate(checklist)
        ]
        score = round(passed / len(checklist) * 100, 1)
        result = "pass" if score >= 85 else ("conditional" if score >= 60 else "fail")
        return {
            "inspection_id": f"fip_{secrets.token_hex(4)}",
            "building_id": building.get("building_id"),
            "inspector": f"{random.choice(['Ahmed', 'Khalid', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Otaibi'])}",
            "inspection_date": date.today().isoformat(),
            "items": items,
            "score": score,
            "result": result,
            "next_inspection_date": (date.today() + timedelta(days=90)).isoformat(),
        }
