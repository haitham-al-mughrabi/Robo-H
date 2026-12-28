import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class HospitalityDataGenerator:
    """
    Robot Framework library for hotel/hospitality test data: hotels, room
    types, reservations, check-ins/outs, folios and housekeeping tasks.

    Examples:
    | ${hotel}= | Generate Hotel |
    | ${reservation}= | Generate Hotel Reservation | hotel=${hotel} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    HOTEL_TYPES = ["Luxury", "Business", "Resort", "Budget", "Boutique", "Serviced Apartment"]
    ROOM_TYPES = ["Single", "Double", "Twin", "Suite", "Family", "Deluxe", "Executive", "Presidential"]
    BED_TYPES = ["King", "Queen", "Twin", "Bunk"]
    VIEWS = ["City", "Sea", "Garden", "Pool", "Desert", "None"]
    RESERVATION_STATUSES = ["confirmed", "confirmed", "checked_in", "checked_out", "cancelled", "no_show", "pending"]
    PAYMENT_STATUSES = ["paid", "paid", "pending", "partial", "refunded", "failed"]
    CHANNELS = ["website", "mobile_app", "call_center", "walk_in", "ota", "travel_agent"]
    HOUSEKEEPING_STATUSES = ["clean", "dirty", "inspected", "out_of_order", "in_progress"]
    CITIES = ["Riyadh", "Jeddah", "Mecca", "Medina", "Dammam", "AlUla", "Abha"]
    AMENITIES = ["wifi", "pool", "gym", "spa", "restaurant", "parking", "airport_shuttle", "meeting_rooms"]
    HOTEL_NAMES = ["Al Noor Grand", "Gulf Palace", "Desert Rose", "Corniche Suites", "Riyadh Crown", "Jeddah Bay"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Hotel Types")
    def get_hotel_types(self):
        """Returns supported hotel types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Hotel Types |
        """
        return list(self.HOTEL_TYPES)

    @keyword("Get Room Types")
    def get_room_types(self):
        """Returns supported room types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Room Types |
        """
        return list(self.ROOM_TYPES)

    @keyword("Generate Hotel")
    def generate_hotel(self, name=None, city=None, hotel_type=None):
        """Generates a hotel profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``hotel_type`` (default ``None``): Optional hotel type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``hotel_id``, ``name``, ``hotel_type``, ``city``, ``address``, ``star_rating``, ``total_rooms``, ``amenities``, ``phone``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Hotel |
        """
        hotel_type = hotel_type or random.choice(self.HOTEL_TYPES)
        if hotel_type not in self.HOTEL_TYPES:
            raise ValueError(f"Unsupported hotel_type '{hotel_type}'")
        city = city or random.choice(self.CITIES)
        return {
            "hotel_id": f"htl_{secrets.token_hex(4)}",
            "name": name or f"{random.choice(self.HOTEL_NAMES)} {city}",
            "hotel_type": hotel_type,
            "city": city,
            "address": f"{random.choice(['King Fahd Rd', 'Al Olaya St', 'Corniche Rd'])} {random.randint(1, 999)}",
            "star_rating": random.randint(1, 5),
            "total_rooms": random.randint(20, 1200),
            "amenities": random.sample(self.AMENITIES, k=random.randint(2, 6)),
            "phone": f"+966{random.randint(11, 59)}{random.randint(1000000, 9999999)}",
            "currency": "SAR",
            "status": random.choice(["open", "open", "open", "renovation", "closed"]),
        }

    @keyword("Generate Hotel Room")
    def generate_hotel_room(self, hotel=None, room_type=None):
        """Generates a hotel room with floor, beds and nightly rate.

        Arguments:
        - ``hotel`` (default ``None``): Optional hotel value; the default or a generated value is used when omitted.
        - ``room_type`` (default ``None``): Optional room type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``room_id``, ``hotel_id``, ``room_number``, ``floor``, ``room_type``, ``bed_type``, ``view``, ``capacity_adults``, ``capacity_children``, ``size_sqm``, ``nightly_rate``, ``currency``, ``smoking``, ``accessible``, ``status``, ``Single``, ``Double``, ``Twin``, ``Suite``, ``Family``, ``Deluxe``, ``Executive``, ``Presidential``.

        Example:
        | ${result}= | Generate Hotel Room |
        """
        hotel = hotel or self.generate_hotel()
        room_type = room_type or random.choice(self.ROOM_TYPES)
        if room_type not in self.ROOM_TYPES:
            raise ValueError(f"Unsupported room_type '{room_type}'")
        base = {"Single": 250, "Double": 350, "Twin": 350, "Suite": 900, "Family": 650, "Deluxe": 550, "Executive": 800, "Presidential": 5000}.get(room_type, 400)
        return {
            "room_id": f"rm_{secrets.token_hex(4)}",
            "hotel_id": hotel.get("hotel_id"),
            "room_number": f"{random.randint(1, 30):02d}{random.randint(1, 30):02d}",
            "floor": random.randint(1, 30),
            "room_type": room_type,
            "bed_type": random.choice(self.BED_TYPES),
            "view": random.choice(self.VIEWS),
            "capacity_adults": {"Single": 1, "Double": 2, "Twin": 2, "Suite": 3, "Family": 5, "Deluxe": 3, "Executive": 2, "Presidential": 6}.get(room_type, 2),
            "capacity_children": random.randint(0, 3),
            "size_sqm": round(random.uniform(20, 250), 1),
            "nightly_rate": round(base * random.uniform(0.85, 1.3), 2),
            "currency": hotel.get("currency", "SAR"),
            "smoking": random.choice([False, False, False, True]),
            "accessible": random.choice([True, False]),
            "status": random.choice(["available", "available", "occupied", "reserved", "maintenance", "out_of_order"]),
        }

    @keyword("Generate Hotel Reservation")
    def generate_hotel_reservation(
        self,
        hotel=None,
        room=None,
        nights=None,
        guests=None,
        status=None,
    ):
        """Generates a hotel reservation with calculated stay and total.

        Arguments:
        - ``hotel`` (default ``None``): Optional hotel value; the default or a generated value is used when omitted.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``nights`` (default ``None``): Optional nights value; the default or a generated value is used when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``reservation_id``, ``confirmation_number``, ``hotel_id``, ``hotel_name``, ``room_id``, ``room_type``, ``guest_name``, ``guest_email``, ``guests``, ``nights``, ``check_in``, ``check_out``, ``nightly_rate``, ``subtotal``, ``vat_amount``, ``total``, ``currency``, ``channel``, ``status``, ``payment_status``, ``special_requests``, ``created_at``.

        Example:
        | ${result}= | Generate Hotel Reservation |
        """
        hotel = hotel or self.generate_hotel()
        room = room or self.generate_hotel_room(hotel)
        nights = int(nights) if nights is not None else random.randint(1, 14)
        guests = int(guests) if guests is not None else random.randint(1, 4)
        check_in = date.today() + timedelta(days=random.randint(-5, 30))
        check_out = check_in + timedelta(days=nights)
        rate = float(room.get("nightly_rate", 400.0))
        subtotal = round(rate * nights, 2)
        vat = round(subtotal * 0.15, 2)
        return {
            "reservation_id": f"hrs_{secrets.token_hex(5)}",
            "confirmation_number": f"HTL-{secrets.token_hex(4).upper()}",
            "hotel_id": hotel.get("hotel_id"),
            "hotel_name": hotel.get("name"),
            "room_id": room.get("room_id"),
            "room_type": room.get("room_type"),
            "guest_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
            "guest_email": f"guest_{secrets.token_hex(3)}@example.com",
            "guests": guests,
            "nights": nights,
            "check_in": check_in.isoformat(),
            "check_out": check_out.isoformat(),
            "nightly_rate": rate,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "currency": hotel.get("currency", "SAR"),
            "channel": random.choice(self.CHANNELS),
            "status": status or random.choice(self.RESERVATION_STATUSES),
            "payment_status": random.choice(self.PAYMENT_STATUSES),
            "special_requests": random.choice(["", "High floor", "Late check-in", "Extra bed", "Non-smoking", "Airport pickup"]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Check In Record")
    def generate_check_in_record(self, reservation=None):
        """Generates a hotel check-in/check-out record.

        Arguments:
        - ``reservation`` (default ``None``): Optional reservation value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``checkin_id``, ``reservation_id``, ``guest_name``, ``room_id``, ``checked_in_at``, ``expected_checkout``, ``actual_checkout``, ``id_verified``, ``key_cards_issued``, ``deposit_authorized``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Check In Record |
        """
        reservation = reservation or self.generate_hotel_reservation()
        check_in = self._now() - timedelta(hours=random.randint(1, 48))
        check_out = check_in + timedelta(days=int(reservation.get("nights", 2)))
        return {
            "checkin_id": f"chk_{secrets.token_hex(5)}",
            "reservation_id": reservation.get("reservation_id"),
            "guest_name": reservation.get("guest_name"),
            "room_id": reservation.get("room_id"),
            "checked_in_at": self._iso(check_in),
            "expected_checkout": self._iso(check_out),
            "actual_checkout": self._iso(check_out + timedelta(hours=random.randint(0, 6))) if random.random() < 0.6 else None,
            "id_verified": random.choice([True, True, True, False]),
            "key_cards_issued": random.randint(1, 3),
            "deposit_authorized": round(random.uniform(200, 2000), 2),
            "currency": reservation.get("currency", "SAR"),
            "status": random.choice(["checked_in", "checked_in", "checked_out", "cancelled"]),
        }

    @keyword("Generate Housekeeping Task")
    def generate_housekeeping_task(self, hotel=None, room=None, priority=None):
        """Generates a housekeeping/cleaning task for a room.

        Arguments:
        - ``hotel`` (default ``None``): Optional hotel value; the default or a generated value is used when omitted.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``task_id``, ``hotel_id``, ``room_id``, ``room_number``, ``task_type``, ``priority``, ``status``, ``assigned_to``, ``scheduled_for``, ``started_at``, ``completed_at``, ``notes``.

        Example:
        | ${result}= | Generate Housekeeping Task |
        """
        hotel = hotel or self.generate_hotel()
        room = room or self.generate_hotel_room(hotel)
        return {
            "task_id": f"hkt_{secrets.token_hex(4)}",
            "hotel_id": hotel.get("hotel_id"),
            "room_id": room.get("room_id"),
            "room_number": room.get("room_number"),
            "task_type": random.choice(["Daily Cleaning", "Deep Cleaning", "Turndown", "Linen Change", "Maintenance", "Inspection"]),
            "priority": priority or random.choice(["low", "normal", "normal", "high", "urgent"]),
            "status": random.choice(self.HOUSEKEEPING_STATUSES),
            "assigned_to": f"hk_{secrets.token_hex(3)}",
            "scheduled_for": self._iso(self._now() + timedelta(hours=random.randint(0, 8))),
            "started_at": self._iso(self._now() - timedelta(minutes=random.randint(0, 120))) if random.random() < 0.5 else None,
            "completed_at": self._iso(self._now()) if random.random() < 0.4 else None,
            "notes": random.choice(["", "Guest requested extra towels", "Minibar restock", "AC filter cleaning"]),
        }

    @keyword("Generate Hotel Folio")
    def generate_hotel_folio(self, reservation=None, extra_items=None):
        """Generates a guest folio with room charges, extras and balance.

        Arguments:
        - ``reservation`` (default ``None``): Optional reservation value; the default or a generated value is used when omitted.
        - ``extra_items`` (default ``None``): Optional extra items value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``folio_id``, ``reservation_id``, ``guest_name``, ``room_charges``, ``extras``, ``extras_total``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Hotel Folio |
        """
        reservation = reservation or self.generate_hotel_reservation()
        room_charges = round(float(reservation.get("subtotal", 1000.0)), 2)
        extras = []
        for _ in range(int(extra_items) if extra_items is not None else random.randint(0, 4)):
            qty = random.randint(1, 4)
            price = round(random.uniform(15, 600), 2)
            extras.append(
                {
                    "description": random.choice(["Breakfast buffet", "Minibar", "Laundry", "Spa treatment", "Airport transfer", "Room service", "Parking"]),
                    "quantity": qty,
                    "unit_price": price,
                    "amount": round(qty * price, 2),
                }
            )
        extras_total = round(sum(item["amount"] for item in extras), 2)
        total = round(room_charges + extras_total, 2)
        paid = round(total * random.uniform(0.5, 1.0), 2) if random.random() < 0.7 else 0.0
        return {
            "folio_id": f"fol_{secrets.token_hex(5)}",
            "reservation_id": reservation.get("reservation_id"),
            "guest_name": reservation.get("guest_name"),
            "room_charges": room_charges,
            "extras": extras,
            "extras_total": extras_total,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "currency": reservation.get("currency", "SAR"),
            "status": "settled" if paid >= total else random.choice(["open", "partial", "overdue"]),
        }
