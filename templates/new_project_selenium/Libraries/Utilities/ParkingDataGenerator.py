import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ParkingDataGenerator:
    """
    Robot Framework library for parking/smart-city test data: parking facilities,
    spaces, sessions, permits, violations and payments.

    Examples:
    | ${facility}= | Generate Parking Facility |
    | ${session}= | Generate Parking Session | facility=${facility} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FACILITY_TYPES = ["Surface", "Multi-Storey", "Underground", "Street", "Mall", "Airport", "Valet"]
    SPOT_TYPES = ["Standard", "Compact", "Large", "EV", "Accessible", "VIP", "Motorcycle"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]
    PLATE_LETTERS = ["ABC", "XYZ", "KSA", "RHD", "JED", "DMM"]
    PERMIT_TYPES = ["Monthly", "Quarterly", "Annual", "Daily", "Resident", "Employee"]
    PAYMENT_METHODS = ["card", "mada", "apple_pay", "stc_pay", "cash", "wallet"]
    VIOLATION_TYPES = ["Expired Ticket", "No Ticket", "Wrong Zone", "Accessible Space", "Overstay", "Blocking Exit"]
    VIOLATION_STATUSES = ["issued", "paid", "paid", "appealed", "cancelled", "overdue"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    def _plate(self):
        return f"{random.randint(1000, 9999)} {random.choice(self.PLATE_LETTERS)}"

    @keyword("Get Facility Types")
    def get_facility_types(self):
        """Returns supported parking facility types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Facility Types |
        """
        return list(self.FACILITY_TYPES)

    @keyword("Get Spot Types")
    def get_spot_types(self):
        """Returns supported parking space types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Spot Types |
        """
        return list(self.SPOT_TYPES)

    @keyword("Generate Parking Facility")
    def generate_parking_facility(self, name=None, facility_type=None, city=None):
        """Generates a parking facility with capacity and tariff.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``facility_type`` (default ``None``): Optional facility type override.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``facility_id``, ``name``, ``facility_type``, ``city``, ``address``, ``total_spaces``, ``available_spaces``, ``occupancy_percent``, ``hourly_rate``, ``daily_cap``, ``currency``, ``ev_charging``, ``status``.

        Example:
        | ${result}= | Generate Parking Facility |
        """
        facility_type = facility_type or random.choice(self.FACILITY_TYPES)
        if facility_type not in self.FACILITY_TYPES:
            raise ValueError(f"Unsupported facility_type '{facility_type}'")
        city = city or random.choice(self.CITIES)
        total = random.randint(20, 1200)
        occupied = random.randint(0, total)
        return {
            "facility_id": f"pkg_{secrets.token_hex(4)}",
            "name": name or f"{city} {facility_type} Parking {random.randint(1, 9)}",
            "facility_type": facility_type,
            "city": city,
            "address": f"{random.choice(['King Fahd Rd', 'Al Olaya St', 'Corniche Rd', 'Tahlia St'])} {random.randint(1, 999)}",
            "total_spaces": total,
            "available_spaces": total - occupied,
            "occupancy_percent": round(occupied / total * 100, 1),
            "hourly_rate": round(random.choice([0.0, 2.0, 3.0, 5.0, 8.0]), 2),
            "daily_cap": round(random.choice([15.0, 25.0, 40.0, 60.0]), 2),
            "currency": "SAR",
            "ev_charging": random.choice([True, False]),
            "status": random.choice(["open", "open", "open", "full", "closed"]),
        }

    @keyword("Generate Parking Space")
    def generate_parking_space(self, facility=None, spot_type=None):
        """Generates an individual parking space.

        Arguments:
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``spot_type`` (default ``None``): Optional spot type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``space_id``, ``facility_id``, ``level``, ``space_number``, ``type``, ``status``, ``near_elevator``, ``covered``, ``hourly_rate``.

        Example:
        | ${result}= | Generate Parking Space |
        """
        facility = facility or self.generate_parking_facility()
        spot_type = spot_type or random.choice(self.SPOT_TYPES)
        if spot_type not in self.SPOT_TYPES:
            raise ValueError(f"Unsupported spot_type '{spot_type}'")
        level = random.choice(["G", "B1", "B2", "L1", "L2", "L3"])
        return {
            "space_id": f"spc_{secrets.token_hex(4)}",
            "facility_id": facility.get("facility_id"),
            "level": level,
            "space_number": f"{level}-{random.randint(1, 399):03d}",
            "type": spot_type,
            "status": random.choice(["available", "available", "occupied", "reserved", "out_of_service"]),
            "near_elevator": random.choice([True, False]),
            "covered": level != "G",
            "hourly_rate": facility.get("hourly_rate", 3.0),
        }

    @keyword("Generate Parking Session")
    def generate_parking_session(self, facility=None, space=None, plate_number=None):
        """Generates a parking session with computed duration and fee.

        Arguments:
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``space`` (default ``None``): Optional coworking space dictionary used to link fields.
        - ``plate_number`` (default ``None``): Optional plate number value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``facility_id``, ``space_id``, ``space_number``, ``plate_number``, ``entry_time``, ``exit_time``, ``duration_minutes``, ``fee``, ``currency``, ``payment_status``, ``payment_method``, ``status``.

        Example:
        | ${result}= | Generate Parking Session |
        """
        facility = facility or self.generate_parking_facility()
        space = space or self.generate_parking_space(facility)
        entry = self._now() - timedelta(minutes=random.randint(10, 600))
        duration = random.randint(10, 480)
        exit_time = entry + timedelta(minutes=duration)
        hourly = float(facility.get("hourly_rate", 3.0))
        cap = float(facility.get("daily_cap", 40.0)) if facility.get("daily_cap") is not None else 40.0
        fee = round(min(cap, (duration / 60.0) * hourly), 2) if hourly > 0 else 0.0
        return {
            "session_id": f"psn_{secrets.token_hex(5)}",
            "facility_id": facility.get("facility_id"),
            "space_id": space.get("space_id"),
            "space_number": space.get("space_number"),
            "plate_number": plate_number or self._plate(),
            "entry_time": self._iso(entry),
            "exit_time": self._iso(exit_time),
            "duration_minutes": duration,
            "fee": fee,
            "currency": facility.get("currency", "SAR"),
            "payment_status": random.choice(["paid", "paid", "pending", "waived", "unpaid"]),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "status": random.choice(["completed", "completed", "active", "overstay"]),
        }

    @keyword("Generate Parking Permit")
    def generate_parking_permit(self, facility=None, permit_type=None):
        """Generates a parking permit with validity and vehicle details.

        Arguments:
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``permit_type`` (default ``None``): Optional permit type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``facility_id``, ``permit_type``, ``holder_name``, ``plate_number``, ``start_date``, ``end_date``, ``fee``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Parking Permit |
        """
        facility = facility or self.generate_parking_facility()
        permit_type = permit_type or random.choice(self.PERMIT_TYPES)
        start = date.today() - timedelta(days=random.randint(0, 30))
        days = {"Daily": 1, "Monthly": 30, "Quarterly": 90, "Annual": 365, "Resident": 365, "Employee": 365}.get(permit_type, 30)
        return {
            "permit_id": f"prm_{secrets.token_hex(5)}",
            "permit_number": f"{permit_type[:3].upper()}-{random.randint(100000, 999999)}",
            "facility_id": facility.get("facility_id"),
            "permit_type": permit_type,
            "holder_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "plate_number": self._plate(),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=days)).isoformat(),
            "fee": round(random.uniform(20, 4500), 2),
            "currency": "SAR",
            "status": random.choice(["active", "active", "active", "expired", "suspended", "cancelled"]),
        }

    @keyword("Generate Parking Violation")
    def generate_parking_violation(self, session=None, violation_type=None, status=None):
        """Generates a parking violation notice/ticket.

        Arguments:
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.
        - ``violation_type`` (default ``None``): Optional fishing violation type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``violation_id``, ``violation_number``, ``facility_id``, ``session_id``, ``plate_number``, ``violation_type``, ``issued_at``, ``fine_amount``, ``currency``, ``status``, ``due_date``, ``issued_by``, ``appeal_reason``.

        Example:
        | ${result}= | Generate Parking Violation |
        """
        session = session or self.generate_parking_session()
        issued = self._now() - timedelta(hours=random.randint(1, 240))
        return {
            "violation_id": f"vio_{secrets.token_hex(5)}",
            "violation_number": f"PV-{random.randint(10000000, 99999999)}",
            "facility_id": session.get("facility_id"),
            "session_id": session.get("session_id"),
            "plate_number": session.get("plate_number"),
            "violation_type": violation_type or random.choice(self.VIOLATION_TYPES),
            "issued_at": self._iso(issued),
            "fine_amount": round(random.choice([50, 100, 150, 200, 300, 500]), 2),
            "currency": "SAR",
            "status": status or random.choice(self.VIOLATION_STATUSES),
            "due_date": (issued + timedelta(days=30)).date().isoformat(),
            "issued_by": f"officer_{secrets.token_hex(3)}",
            "appeal_reason": random.choice(["", "", "Sign unreadable", "App malfunction", "Medical emergency"]),
        }
