import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class IndoorPlaygroundDataGenerator:
    """
    Robot Framework library for indoor-playground test data: playgrounds, play
    zones, visitors, passes, party packages, birthday bookings, events, staff,
    memberships and invoices.

    Generators are dynamic and accept explicit optional values plus an
    ``overrides`` dictionary for field-level customization.

    Examples:
    | ${playground}= | Generate Indoor Playground | city=Riyadh |
    | ${zone}= | Generate Play Zone | zone_type="Soft Play" |
    | ${party}= | Generate Birthday Party Booking | guests=12 | hours=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ZONE_TYPES = ["Toddler Area", "Soft Play", "Climbing Wall", "Trampoline", "Ball Pit", "Slides", "Arcade", "Cafe", "Party Room", "Sensory Room", "Laser Maze", "Ninja Course"]
    PARTY_PACKAGES = {"Basic": 399.0, "Deluxe": 699.0, "Premium": 1099.0, "VIP": 1799.0}
    MEMBERSHIP_TIERS = {"Monthly": 199.0, "Family Monthly": 349.0, "Weekday": 149.0, "Annual": 1999.0, "VIP": 2999.0}
    PASS_TYPES = ["1 Hour", "2 Hours", "All Day", "Unlimited", "Toddler Pass", "Family Pass", "After School", "Weekend Pass"]
    EVENT_TYPES = ["Kids Party", "School Trip", "Family Fun Day", "Sensory Morning", "Holiday Camp", "Toddler Morning", "Sports Day"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    PLAYGROUND_NAMES = ["Happy Kids Play", "Little Explorers", "Fun Land", "Bounce House", "Play Kingdom", "Tiny World", "Jungle Play", "Smile Playground"]
    CAFE_ITEMS = ["Kids Meal", "Pizza", "Juice", "Popcorn", "Cake", "Sandwich", "Coffee", "Fruit Cup"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(IndoorPlaygroundDataGenerator.FIRST_NAMES)} {random.choice(IndoorPlaygroundDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Indoor Playground Zone Types")
    def get_indoor_playground_zone_types(self):
        """Returns supported indoor playground zone types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Indoor Playground Zone Types |
        """
        return list(self.ZONE_TYPES)

    @keyword("Get Indoor Playground Party Packages")
    def get_indoor_playground_party_packages(self):
        """Returns supported birthday party package names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Indoor Playground Party Packages |
        """
        return list(self.PARTY_PACKAGES.keys())

    @keyword("Generate Indoor Playground")
    def generate_indoor_playground(self, name=None, city=None, status=None, overrides=None):
        """Generates an indoor playground with zones, capacity, pass prices and amenities.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``playground_id``, ``playground_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``zones_count``, ``zone_types``, ``floor_area_sqm``, ``max_capacity``, ``age_min``, ``age_max``, ``hourly_pass_price``, ``two_hour_pass_price``, ``all_day_pass_price``, ``adult_entry_free``, ``socks_required``, ``party_rooms_count``, ``cafe``, ``arcade``, ``gift_shop``, ``lockers``, ``parking_spaces``, ``wheelchair_accessible``, ``staff_count``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Indoor Playground |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.PLAYGROUND_NAMES)} {city}"
        zone_count = random.randint(5, 12)
        pass_price = round(random.uniform(35, 95), 2)
        record = {
            "playground_id": f"inp_{secrets.token_hex(4)}",
            "playground_code": f"INP-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"play_{secrets.token_hex(3)}@playground.example.sa",
            "website": f"https://www.play_{secrets.token_hex(2)}.example.sa",
            "zones_count": zone_count,
            "zone_types": random.sample(self.ZONE_TYPES, k=min(zone_count, len(self.ZONE_TYPES))),
            "floor_area_sqm": random.randint(500, 5000),
            "max_capacity": random.randint(80, 600),
            "age_min": random.choice([0, 1, 2, 3, 4]),
            "age_max": random.choice([8, 10, 12, 14]),
            "hourly_pass_price": pass_price,
            "two_hour_pass_price": round(pass_price * 1.6, 2),
            "all_day_pass_price": round(pass_price * 2.6, 2),
            "adult_entry_free": True,
            "socks_required": True,
            "party_rooms_count": random.randint(1, 6),
            "cafe": random.choice([True, True, False]),
            "arcade": random.choice([True, True, False]),
            "gift_shop": random.choice([True, False]),
            "lockers": random.choice([True, True, False]),
            "parking_spaces": random.randint(15, 150),
            "wheelchair_accessible": random.choice([True, True, False]),
            "staff_count": random.randint(8, 50),
            "opening_hours": random.choice(["09:00-23:00", "10:00-22:00", "09:00-21:00", "12:00-00:00"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(15, 2500),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Weekday toddler sessions", "Birthday packages available", "Cafe on site", "Socks sold at reception"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Play Zone")
    def generate_play_zone(self, playground=None, zone_type=None, capacity=None, status=None, overrides=None):
        """Generates a playground zone with capacity, age range, safety rules and rate.

        Arguments:
        - ``playground`` (default ``None``): Optional playground value; the default or a generated value is used when omitted.
        - ``zone_type`` (default ``None``): Optional zone type override; a realistic value is chosen when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``zone_id``, ``zone_code``, ``playground_id``, ``playground_name``, ``zone_name``, ``zone_type``, ``area_sqm``, ``capacity``, ``in_use``, ``available_spots``, ``age_min``, ``age_max``, ``supervision_ratio_children_per_adult``, ``adults_count_in_zone``, ``max_height_cm``, ``socks_required``, ``safety_mat``, ``staff_assigned``, ``cleaning_log``, ``playground``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Play Zone |
        """
        playground = playground or self.generate_indoor_playground()
        zone_type = zone_type or random.choice(self.ZONE_TYPES)
        cap = int(capacity) if capacity is not None else random.randint(10, 80)
        area = random.randint(40, 500)
        in_use = random.randint(0, cap)
        record = {
            "zone_id": f"inz_{secrets.token_hex(4)}",
            "zone_code": f"ZONE-{zone_type[:3].upper()}-{random.randint(10, 99)}",
            "playground_id": playground.get("playground_id"),
            "playground_name": playground.get("name"),
            "zone_name": f"{zone_type} Zone {random.choice('ABCDEFGH')}",
            "zone_type": zone_type,
            "area_sqm": area,
            "capacity": cap,
            "in_use": in_use,
            "available_spots": cap - in_use,
            "age_min": random.choice([0, 1, 2, 3, 4, 6, 8]),
            "age_max": random.choice([4, 6, 8, 10, 12, 14]),
            "supervision_ratio_children_per_adult": random.choice([3, 4, 5, 6, 8]),
            "adults_count_in_zone": random.randint(0, max(1, cap // 3)),
            "max_height_cm": random.choice([None, 100, 120, 140, 160]),
            "socks_required": True,
            "safety_mat": random.choice(["Foam", "Rubber", "Vinyl", "Ball pit", "Trampoline pads"]),
            "staff_assigned": random.randint(1, 6),
            "cleaning_log": True,
            "playground": playground,
            "status": status or random.choice(["open", "open", "open", "busy", "full", "cleaning", "maintenance", "closed"]),
            "notes": random.choice(["", "Age-checked entry", "Parent supervision required", "Capacity monitored at gate"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Playground Visitor")
    def generate_playground_visitor(self, playground=None, name=None, age=None, guardian_name=None, status=None, overrides=None):
        """Generates a child visitor profile with guardian contact, age group and visits.

        Arguments:
        - ``playground`` (default ``None``): Optional playground value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``age`` (default ``None``): Optional age in years.
        - ``guardian_name`` (default ``None``): Optional guardian name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_code``, ``playground_id``, ``playground_name``, ``name``, ``age``, ``age_group``, ``guardian_name``, ``guardian_phone``, ``guardian_email``, ``wristband_code``, ``has_socks``, ``allergies``, ``emergency_contact_relation``, ``visits_count``, ``loyalty_points``, ``preferred_zone``, ``playground``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Playground Visitor |
        """
        playground = playground or self.generate_indoor_playground()
        name = name or self._person()
        age = int(age) if age is not None else random.randint(1, 12)
        age_group = "Toddler" if age <= 3 else ("Child" if age <= 8 else "Junior")
        record = {
            "visitor_id": f"inv_{secrets.token_hex(4)}",
            "visitor_code": f"VIS-{random.randint(100000, 999999)}",
            "playground_id": playground.get("playground_id"),
            "playground_name": playground.get("name"),
            "name": name,
            "age": age,
            "age_group": age_group,
            "guardian_name": guardian_name or self._person(),
            "guardian_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "guardian_email": f"parent_{random.randint(10, 9999)}@visitor.example.sa",
            "wristband_code": f"WB-{secrets.token_hex(3).upper()}",
            "has_socks": random.choice([True, True, False]),
            "allergies": random.choice(["", "", "Nuts", "Dairy", "Gluten", "Eggs"]),
            "emergency_contact_relation": random.choice(["Mother", "Father", "Guardian", "Grandparent"]),
            "visits_count": random.randint(0, 40),
            "loyalty_points": random.randint(0, 800),
            "preferred_zone": random.choice(self.ZONE_TYPES),
            "playground": playground,
            "status": status or random.choice(["active", "active", "active", "inside", "checked_out", "inactive"]),
            "notes": random.choice(["", "Birthday this week", "First visit", "Needs sensory-friendly session"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Play Pass")
    def generate_play_pass(self, playground=None, visitor=None, pass_type=None, duration_hours=None, status=None, overrides=None):
        """Generates an admission pass with duration, entry/exit times, add-ons and total.

        Arguments:
        - ``playground`` (default ``None``): Optional playground value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``pass_type`` (default ``None``): Optional pass type override; a realistic value is chosen when omitted.
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``pass_id``, ``pass_number``, ``playground_id``, ``playground_name``, ``visitor_id``, ``visitor_name``, ``guardian_name``, ``pass_type``, ``duration_hours``, ``entry_at``, ``exit_at``, ``adults_count``, ``wristband_code``, ``base_price``, ``socks_charge``, ``cafe_charge``, ``subtotal``, ``vat_amount``, ``total``, ``payment_method``, ``playground``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Play Pass |
        """
        playground = playground or self.generate_indoor_playground()
        visitor = visitor or self.generate_playground_visitor(playground=playground)
        pass_type = pass_type or random.choice(self.PASS_TYPES)
        duration = float(duration_hours) if duration_hours is not None else {"1 Hour": 1, "2 Hours": 2, "All Day": 6, "Unlimited": 8, "Toddler Pass": 3, "Family Pass": 4, "After School": 3, "Weekend Pass": 8}.get(pass_type, 2)
        base = float(playground.get("hourly_pass_price", 50.0))
        if pass_type == "All Day":
            price = float(playground.get("all_day_pass_price", base * 2.6))
        elif pass_type in ("2 Hours", "Family Pass"):
            price = float(playground.get("two_hour_pass_price", base * 1.6))
        elif pass_type == "Unlimited":
            price = round(base * 3.5, 2)
        elif pass_type == "Toddler Pass":
            price = round(base * 0.7, 2)
        else:
            price = base
        adults = random.randint(1, 2)
        socks = random.randint(0, 2) * 5.0
        cafe = round(random.uniform(0, 60), 2) if random.choice([True, False]) else 0.0
        subtotal = round(price + socks + cafe, 2)
        vat = round(subtotal * 0.15, 2)
        entered = self._now() - timedelta(hours=random.randint(0, 1))
        record = {
            "pass_id": f"inp_{secrets.token_hex(4)}",
            "pass_number": f"PASS-{random.randint(10000000, 99999999)}",
            "playground_id": playground.get("playground_id"),
            "playground_name": playground.get("name"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "guardian_name": visitor.get("guardian_name"),
            "pass_type": pass_type,
            "duration_hours": duration,
            "entry_at": self._iso(entered),
            "exit_at": self._iso(entered + timedelta(hours=duration)),
            "adults_count": adults,
            "wristband_code": visitor.get("wristband_code"),
            "base_price": round(price, 2),
            "socks_charge": round(socks, 2),
            "cafe_charge": cafe,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Online"]),
            "playground": playground,
            "visitor": visitor,
            "currency": playground.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "expired", "used", "refunded", "cancelled"]),
            "notes": random.choice(["", "Guardian stayed", "Socks purchased", "Cafe order added"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Birthday Party Booking")
    def generate_birthday_party_booking(self, playground=None, visitor=None, package=None, guests=None, hours=None, days_from_now=None, status=None, overrides=None):
        """Generates a birthday party booking with package, guests, extras, deposit and total.

        Arguments:
        - ``playground`` (default ``None``): Optional playground value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``party_booking_id``, ``party_reference``, ``playground_id``, ``playground_name``, ``visitor_id``, ``child_name``, ``guardian_name``, ``guardian_phone``, ``package``, ``package_price``, ``guests``, ``included_guests``, ``extra_guests``, ``extra_guest_price``, ``extra_guest_total``, ``party_date``, ``start_time``, ``duration_hours``, ``party_room``, ``food_menu``, ``cake_included``, ``cake_cost``, ``decoration_package``, ``decoration_cost``, ``party_host_name``, ``character_visit``, ``photography``, ``subtotal``, ``member_discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``deposit``, ``balance_due``, ``currency``, ``playground``, ``visitor``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Birthday Party Booking |
        """
        playground = playground or self.generate_indoor_playground()
        visitor = visitor or self.generate_playground_visitor(playground=playground)
        package = package if package in self.PARTY_PACKAGES else random.choice(list(self.PARTY_PACKAGES.keys()))
        guest_count = int(guests) if guests is not None else random.randint(8, 20)
        duration = float(hours) if hours is not None else random.choice([2, 2.5, 3, 4])
        day = self._date_from_days(days_from_now)
        base = self.PARTY_PACKAGES[package]
        extra_guest_price = round(random.uniform(25, 55), 2)
        included_guests = 10
        extra_guests = max(0, guest_count - included_guests)
        extra_guest_total = round(extra_guests * extra_guest_price, 2)
        cake = round(random.uniform(0, 180), 2) if random.choice([True, False]) else 0.0
        decorations = random.choice([0.0, 0.0, 100.0, 180.0, 250.0])
        subtotal = round(base + extra_guest_total + cake + decorations, 2)
        discount_pct = 10 if visitor.get("visits_count", 0) >= 5 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        record = {
            "party_booking_id": f"inb_{secrets.token_hex(4)}",
            "party_reference": f"PARTY-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "playground_id": playground.get("playground_id"),
            "playground_name": playground.get("name"),
            "visitor_id": visitor.get("visitor_id"),
            "child_name": visitor.get("name"),
            "guardian_name": visitor.get("guardian_name"),
            "guardian_phone": visitor.get("guardian_phone"),
            "package": package,
            "package_price": base,
            "guests": guest_count,
            "included_guests": included_guests,
            "extra_guests": extra_guests,
            "extra_guest_price": extra_guest_price,
            "extra_guest_total": extra_guest_total,
            "party_date": day.isoformat(),
            "start_time": random.choice(["11:00", "12:00", "14:00", "16:00", "18:00"]),
            "duration_hours": duration,
            "party_room": f"Party Room {random.randint(1, 4)}",
            "food_menu": random.sample(self.CAFE_ITEMS, k=random.randint(2, 5)),
            "cake_included": cake > 0,
            "cake_cost": cake,
            "decoration_package": decorations > 0,
            "decoration_cost": decorations,
            "party_host_name": self._person(),
            "character_visit": random.choice([True, False]),
            "photography": random.choice([True, False]),
            "subtotal": subtotal,
            "member_discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": total,
            "deposit": round(total * 0.35, 2),
            "balance_due": round(total - round(total * 0.35, 2), 2),
            "currency": playground.get("currency", "SAR"),
            "playground": playground,
            "visitor": visitor,
            "status": status or random.choice(["inquiry", "pending", "confirmed", "confirmed", "completed", "completed", "cancelled", "rescheduled"]),
            "notes": random.choice(["", "Birthday cake requested", "Allergy awareness needed", "Room setup 30 minutes early", "Extra chairs requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Playground Event")
    def generate_playground_event(self, playground=None, event_type=None, start_date=None, capacity=None, status=None, overrides=None):
        """Generates a playground event with schedule, capacity, fee and staffing.

        Arguments:
        - ``playground`` (default ``None``): Optional playground value; the default or a generated value is used when omitted.
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``playground_id``, ``playground_name``, ``title``, ``event_type``, ``date``, ``start_time``, ``duration_hours``, ``capacity``, ``registered_count``, ``ticket_price``, ``adult_required``, ``host_name``, ``staff_assigned``, ``activities``, ``playground``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Playground Event |
        """
        playground = playground or self.generate_indoor_playground()
        event_type = event_type or random.choice(self.EVENT_TYPES)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        cap = int(capacity) if capacity is not None else random.randint(30, 250)
        price = 0.0 if event_type in ("Family Fun Day", "Toddler Morning") else round(random.uniform(15, 90), 2)
        record = {
            "event_id": f"ine_{secrets.token_hex(4)}",
            "event_code": f"EV-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "playground_id": playground.get("playground_id"),
            "playground_name": playground.get("name"),
            "title": f"{event_type} at {playground.get('name', 'Indoor Playground')}",
            "event_type": event_type,
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "11:00", "15:00", "17:00"]),
            "duration_hours": random.choice([2, 3, 4, 5]),
            "capacity": cap,
            "registered_count": random.randint(0, cap),
            "ticket_price": price,
            "adult_required": True,
            "host_name": self._person(),
            "staff_assigned": random.randint(2, 15),
            "activities": random.sample(["Free play", "Games", "Arts & crafts", "Face painting", "Puppet show", "Dance party", "Snacks"], k=random.randint(2, 5)),
            "playground": playground,
            "currency": playground.get("currency", "SAR"),
            "status": status or random.choice(["planned", "open", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Socks required", "Parent supervision required", "Registration recommended"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Playground Membership")
    def generate_playground_membership(self, playground=None, visitor=None, tier=None, months=None, status=None, overrides=None):
        """Generates a playground membership with tier, fees, discounts and validity.

        Arguments:
        - ``playground`` (default ``None``): Optional playground value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``playground_id``, ``playground_name``, ``visitor_id``, ``visitor_name``, ``tier``, ``months``, ``monthly_fee``, ``total_fee``, ``discount_percent``, ``free_adult_entries``, ``guest_passes``, ``party_discount_percent``, ``start_date``, ``end_date``, ``auto_renew``, ``playground``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Playground Membership |
        """
        playground = playground or self.generate_indoor_playground()
        visitor = visitor or self.generate_playground_visitor(playground=playground)
        tier = tier if tier in self.MEMBERSHIP_TIERS else random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([1, 3, 6, 12])
        monthly = self.MEMBERSHIP_TIERS[tier] if tier != "Annual" else round(self.MEMBERSHIP_TIERS[tier] / 12.0, 2)
        if tier == "VIP":
            monthly = round(self.MEMBERSHIP_TIERS[tier] / 12.0, 2)
        total = round(monthly * duration, 2)
        start = self._now().date()
        record = {
            "membership_id": f"inmem_{secrets.token_hex(4)}",
            "membership_number": f"INM-{random.randint(100000, 999999)}",
            "playground_id": playground.get("playground_id"),
            "playground_name": playground.get("name"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "tier": tier,
            "months": duration,
            "monthly_fee": monthly,
            "total_fee": total,
            "discount_percent": {"Monthly": 15, "Family Monthly": 20, "Weekday": 25, "Annual": 25, "VIP": 35}.get(tier, 15),
            "free_adult_entries": 2 if tier in ("Family Monthly", "Annual", "VIP") else 1,
            "guest_passes": 2 if tier in ("Annual", "VIP") else 0,
            "party_discount_percent": 15 if tier in ("Annual", "VIP") else 10,
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration * 30)).isoformat(),
            "auto_renew": random.choice([True, True, False]),
            "playground": playground,
            "visitor": visitor,
            "currency": playground.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Birthday discount included", "Weekday unlimited play", "Family pass shared"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Playground Staff")
    def generate_playground_staff(self, playground=None, name=None, role=None, status=None, overrides=None):
        """Generates a playground staff member with role, certifications and shift info.

        Arguments:
        - ``playground`` (default ``None``): Optional playground value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``staff_id``, ``staff_code``, ``playground_id``, ``playground_name``, ``name``, ``email``, ``phone``, ``role``, ``experience_years``, ``certifications``, ``languages``, ``shift``, ``hourly_rate``, ``rating``, ``playground``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Playground Staff |
        """
        playground = playground or self.generate_indoor_playground()
        name = name or self._person()
        record = {
            "staff_id": f"ins_{secrets.token_hex(4)}",
            "staff_code": f"STF-{random.randint(10000, 99999)}",
            "playground_id": playground.get("playground_id"),
            "playground_name": playground.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@playground.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "role": role or random.choice(["Play Worker", "Party Host", "Supervisor", "Cashier", "Cafe Staff", "Cleaning Staff", "Manager", "First Aid Officer"]),
            "experience_years": random.randint(0, 15),
            "certifications": random.sample(["First Aid", "Child Safeguarding", "Food Safety", "Fire Safety", "Playwork"], k=random.randint(1, 4)),
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "shift": random.choice(["Morning", "Evening", "Weekend", "Full Day", "Rotating"]),
            "hourly_rate": round(random.uniform(25, 80), 2),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "playground": playground,
            "status": status or random.choice(["active", "active", "active", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Party host trained", "First aid certified", "Weekend shift"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Indoor Playground Invoice")
    def generate_indoor_playground_invoice(self, playground=None, pass_record=None, party_booking=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled invoice from passes, party bookings and/or memberships.

        Arguments:
        - ``playground`` (default ``None``): Optional playground value; the default or a generated value is used when omitted.
        - ``pass_record`` (default ``None``): Optional pass record value; the default or a generated value is used when omitted.
        - ``party_booking`` (default ``None``): Optional party booking value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``playground_id``, ``playground_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``playground``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Indoor Playground Invoice |
        """
        playground = playground or self.generate_indoor_playground()
        items = []
        if pass_record:
            items.append({"description": f"{pass_record.get('pass_type', 'Play pass')} - {pass_record.get('visitor_name', '')}", "quantity": 1, "unit_price": float(pass_record.get("subtotal", 0.0))})
        if party_booking:
            items.append({"description": f"Birthday party {party_booking.get('package', '')} ({party_booking.get('guests', 0)} guests)", "quantity": 1, "unit_price": float(party_booking.get("subtotal", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("total_fee", 0.0))})
        if not items:
            items.append({"description": "Playground general admission", "quantity": 1, "unit_price": float(playground.get("hourly_pass_price", 50.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"ini_{secrets.token_hex(4)}",
            "invoice_number": f"INV-INP-{random.randint(100000, 999999)}",
            "playground_id": playground.get("playground_id"),
            "playground_name": playground.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": playground.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Online"]),
            "playground": playground,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Party deposit applied", "Member discount applied"]),
        }
        return self._merge_overrides(record, overrides)
