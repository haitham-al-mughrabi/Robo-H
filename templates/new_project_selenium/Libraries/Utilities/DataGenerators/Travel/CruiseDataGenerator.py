import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CruiseDataGenerator:
    """
    Robot Framework library for cruise-line test data: cruise lines, ships,
    itineraries, cabins, bookings, excursions, onboard accounts and reviews.

    Examples:
    | ${ship}= | Generate Cruise Ship | cruise_line="Saudi Cruise" |
    | ${itinerary}= | Generate Cruise Itinerary | ship=${ship} |
    | ${booking}= | Generate Cruise Booking | itinerary=${itinerary} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CRUISE_LINES = ["Saudi Cruise", "MSC Cruises", "Royal Caribbean", "Costa Cruises", "Norwegian Cruise Line", "Princess Cruises", "AIDA", "Disney Cruise Line", "Local Red Sea Line"]
    SHIP_TYPES = ["Mega Ship", "Premium Ship", "Luxury Ship", "Expedition Ship", "Small Ship", "Family Ship", "Adventure Ship", "Resort Ship"]
    PORTS = ["Jeddah", "Yanbu", "AlUla (Duba)", "Riyadh (Dammam)", "Dubai", "Doha", "Muscat", "Aqaba", "Sharm El Sheikh", "Cairo (Sokhna)", "Aden", "Salalah", "Athens", "Barcelona", "Miami"]
    CABIN_TYPES = [("Inside", 500, 2), ("Ocean View", 750, 2), ("Balcony", 1100, 2), ("Mini Suite", 1600, 3), ("Suite", 2800, 4), ("Family Suite", 3200, 5), ("Single Studio", 900, 1), ("Spa Cabin", 1300, 2)]
    EXCURSIONS = ["City Walking Tour", "Snorkeling Trip", "Desert Safari", "Historical Old Town Tour", "Scuba Diving", "Local Market Visit", "Museum Entry", "Camel Ride", "Beach Day", "Kayaking", "Fishing Trip", "Shopping Transfer"]
    BOOKING_STATUSES = ["held", "pending", "deposit_paid", "confirmed", "confirmed", "final_payment", "checked_in", "completed", "cancelled", "no_show"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Medina", "Khobar", "Dubai", "Doha", "Cairo", "Amman", "London", "Paris"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    SHIP_NAMES = ["Red Sea Pearl", "Desert Princess", "Arabia Star", "Coral Voyager", "Golden Horizon", "Jewel of Jeddah", "Sea Breeze", "Royal Sands", "Oasis Explorer", "Blue Mirage"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CruiseDataGenerator.FIRST_NAMES)} {random.choice(CruiseDataGenerator.LAST_NAMES)}"

    @keyword("Get Cruise Lines")
    def get_cruise_lines(self):
        """Returns supported cruise lines.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cruise Lines |
        """
        return list(self.CRUISE_LINES)

    @keyword("Get Cruise Cabin Types")
    def get_cruise_cabin_types(self):
        """Returns supported cabin types with base price and capacity.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``type``, ``base_price``, ``occupancy``, ``currency``.

        Example:
        | ${values}= | Get Cruise Cabin Types |
        """
        return [{"type": name, "base_price": price, "occupancy": occ, "currency": "SAR"} for name, price, occ in self.CABIN_TYPES]

    @keyword("Generate Cruise Ship")
    def generate_cruise_ship(self, name=None, cruise_line=None, ship_type=None, capacity=None, status=None):
        """Generates a cruise ship with capacity, decks, cabins, facilities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``cruise_line`` (default ``None``): Optional cruise line value; the default or a generated value is used when omitted.
        - ``ship_type`` (default ``None``): Optional ship type override; a realistic value is chosen when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``ship_id``, ``imo_number``, ``name``, ``cruise_line``, ``ship_type``, ``built_year``, ``refurbished_year``, ``flag``, ``guest_capacity``, ``crew_count``, ``cabins_count``, ``decks_count``, ``tonnage_gt``, ``length_m``, ``beam_m``, ``speed_knots``, ``home_ports``, ``sailing_regions``, ``restaurants_count``, ``bars_count``, ``pools_count``, ``theaters_count``, ``spa``, ``casino``, ``kids_club``, ``waterpark``, ``wifi_included``, ``all_inclusive``, ``family_friendly``, ``accessible_cabins``, ``christened_by``, ``rating``, ``reviews_count``, ``status``.

        Example:
        | ${result}= | Generate Cruise Ship |
        """
        cruise_line = cruise_line or random.choice(self.CRUISE_LINES)
        if cruise_line not in self.CRUISE_LINES:
            cruise_line = random.choice(self.CRUISE_LINES)
        ship_type = ship_type or random.choice(self.SHIP_TYPES)
        if ship_type not in self.SHIP_TYPES:
            ship_type = random.choice(self.SHIP_TYPES)
        cap = int(capacity) if capacity is not None else random.choice([200, 400, 1200, 2500, 4000, 5500, 6500])
        cabins = int(cap / random.uniform(2.0, 2.8))
        return {
            "ship_id": f"shp_{secrets.token_hex(4)}",
            "imo_number": f"{random.randint(9000000, 9999999)}",
            "name": name or random.choice(self.SHIP_NAMES),
            "cruise_line": cruise_line,
            "ship_type": ship_type,
            "built_year": random.randint(2000, 2025),
            "refurbished_year": random.randint(2015, 2026),
            "flag": random.choice(["Saudi Arabia", "Panama", "Bahamas", "Malta", "Liberia", "Marshall Islands", "UAE"]),
            "guest_capacity": cap,
            "crew_count": int(cap * random.uniform(0.35, 0.7)),
            "cabins_count": cabins,
            "decks_count": random.randint(6, 20),
            "tonnage_gt": int(cap * random.uniform(30, 60)),
            "length_m": round(random.uniform(120, 365), 1),
            "beam_m": round(random.uniform(20, 50), 1),
            "speed_knots": round(random.uniform(16, 26), 1),
            "home_ports": random.sample(self.PORTS[:10], k=min(len(self.PORTS[:10]), random.randint(1, 3))),
            "sailing_regions": random.sample(["Red Sea", "Arabian Gulf", "Mediterranean", "Caribbean", "Northern Europe", "Alaska", "Asia", "Transatlantic"], k=random.randint(1, 3)),
            "restaurants_count": random.randint(3, 25),
            "bars_count": random.randint(2, 20),
            "pools_count": random.randint(1, 6),
            "theaters_count": random.randint(0, 3),
            "spa": random.choice([True, True, False]),
            "casino": random.choice([True, False]),
            "kids_club": random.choice([True, True, False]),
            "waterpark": random.choice([True, False]),
            "wifi_included": random.choice([False, False, True]),
            "all_inclusive": random.choice([False, False, True]),
            "family_friendly": random.choice([True, True, False]),
            "accessible_cabins": random.randint(2, 80),
            "christened_by": self._person() if random.random() < 0.7 else None,
            "rating": round(random.uniform(3.8, 5.0), 1),
            "reviews_count": random.randint(20, 5000),
            "status": status or random.choice(["in_service", "in_service", "in_service", "dry_dock", "on_order", "chartered", "retired"]),
        }

    @keyword("Generate Cruise Itinerary")
    def generate_cruise_itinerary(self, ship=None, itinerary_name=None, region=None, nights=None, days_from_now=None, status=None):
        """Generates a cruise itinerary with sailing dates, ports of call and nightly pricing.

        Arguments:
        - ``ship`` (default ``None``): Optional ship value; the default or a generated value is used when omitted.
        - ``itinerary_name`` (default ``None``): Optional itinerary name override; a realistic value is chosen when omitted.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``nights`` (default ``None``): Optional nights value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``itinerary_id``, ``itinerary_code``, ``name``, ``ship_id``, ``ship_name``, ``cruise_line``, ``region``, ``nights``, ``days_count``, ``sailing_date``, ``return_date``, ``embarkation_port``, ``disembarkation_port``, ``ports_of_call``, ``ports_count``, ``sea_days``, ``days``, ``inside_price_from``, ``balcony_price_from``, ``suite_price_from``, ``single_supplement_percent``, ``taxes_fees_per_person``, ``currency``, ``booking_deadline``, ``cabin_availability_percent``, ``promotion``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Cruise Itinerary |
        """
        ship = ship or self.generate_cruise_ship()
        region = region or random.choice(ship.get("sailing_regions", ["Red Sea", "Arabian Gulf", "Mediterranean"]))
        nights = int(nights) if nights is not None else random.choice([2, 3, 4, 5, 7, 10, 12, 14])
        sailing = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-30, 7, 14, 30, 60, 90, 120]))
        ports = self.PORTS[:10] if region in ("Red Sea", "Arabian Gulf") else self.PORTS[8:]
        start_port = random.choice(ports)
        port_pool = [p for p in ports if p != start_port]
        days = [{"day": 1, "port": start_port, "arrival": None, "departure": random.choice(["17:00", "18:00", "20:00"]), "type": "embarkation", "at_sea": False, "excursions": random.sample(self.EXCURSIONS, k=random.randint(0, 2))}]
        for index in range(2, nights + 1):
            if random.random() < 0.25:
                days.append({"day": index, "port": None, "arrival": None, "departure": None, "type": "sea_day", "at_sea": True, "excursions": []})
            else:
                port = random.choice(port_pool)
                days.append({"day": index, "port": port, "arrival": random.choice(["07:00", "08:00", "09:00"]), "departure": random.choice(["16:00", "17:00", "18:30", "20:00"]), "type": "port_call", "at_sea": False, "excursions": random.sample(self.EXCURSIONS, k=random.randint(1, 4))})
        days.append({"day": nights + 1, "port": start_port, "arrival": random.choice(["06:00", "07:00", "08:00"]), "departure": None, "type": "disembarkation", "at_sea": False, "excursions": []})
        base_price = round(random.uniform(800, 6500) * (nights / 7.0), 2)
        return {
            "itinerary_id": f"crt_{secrets.token_hex(4)}",
            "itinerary_code": f"IT-{sailing.year}-{random.randint(1000, 9999)}",
            "name": itinerary_name or f"{nights}-Night {region} Cruise from {start_port}",
            "ship_id": ship.get("ship_id"),
            "ship_name": ship.get("name"),
            "cruise_line": ship.get("cruise_line"),
            "region": region,
            "nights": nights,
            "days_count": nights + 1,
            "sailing_date": sailing.isoformat(),
            "return_date": (sailing + timedelta(days=nights)).isoformat(),
            "embarkation_port": start_port,
            "disembarkation_port": start_port,
            "ports_of_call": [d["port"] for d in days if d["port"]],
            "ports_count": len(set(d["port"] for d in days if d["port"])),
            "sea_days": sum(1 for d in days if d["at_sea"]),
            "days": days,
            "inside_price_from": base_price,
            "balcony_price_from": round(base_price * random.uniform(1.4, 1.9), 2),
            "suite_price_from": round(base_price * random.uniform(2.5, 4.0), 2),
            "single_supplement_percent": random.choice([50, 75, 100]),
            "taxes_fees_per_person": round(random.uniform(120, 850), 2),
            "currency": "SAR",
            "booking_deadline": (sailing - timedelta(days=random.choice([7, 14, 30, 45]))).isoformat(),
            "cabin_availability_percent": random.randint(5, 95),
            "promotion": random.choice([None, None, "Early Bird 20%", "Kids Sail Free", "Free Drink Package", "Free Excursion Credit", "Spa Credit"]),
            "status": status or random.choice(["on_sale", "on_sale", "on_sale", "limited", "sold_out", "chartered", "cancelled", "sailed"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 180))),
        }

    @keyword("Generate Cruise Cabin")
    def generate_cruise_cabin(self, ship=None, cabin_type=None, deck=None, cabin_number=None, status=None):
        """Generates a cruise cabin with deck, number, capacity, price, amenities and status.

        Arguments:
        - ``ship`` (default ``None``): Optional ship value; the default or a generated value is used when omitted.
        - ``cabin_type`` (default ``None``): Optional cabin type override; a realistic value is chosen when omitted.
        - ``deck`` (default ``None``): Optional deck value; the default or a generated value is used when omitted.
        - ``cabin_number`` (default ``None``): Optional cabin number value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``cabin_id``, ``cabin_number``, ``ship_id``, ``ship_name``, ``deck``, ``deck_name``, ``side``, ``cabin_type``, ``category``, ``occupancy``, ``max_occupancy``, ``bed_configuration``, ``size_sqm``, ``balcony``, ``balcony_size_sqm``, ``window``, ``connecting``, ``accessible``, ``amenities``, ``price_per_person``, ``price_per_night``, ``currency``, ``obstructed_view``, ``noise_risk``, ``location_note``, ``status``.

        Example:
        | ${result}= | Generate Cruise Cabin |
        """
        ship = ship or self.generate_cruise_ship()
        if cabin_type:
            found = next((c for c in self.CABIN_TYPES if cabin_type.lower() in c[0].lower()), None)
            type_name, base_price, occupancy = found or (cabin_type, random.uniform(500, 3000), 2)
        else:
            type_name, base_price, occupancy = random.choice(self.CABIN_TYPES)
        deck_number = int(deck) if deck is not None else random.randint(1, int(ship.get("decks_count", 12)))
        number = str(cabin_number) if cabin_number is not None else f"{deck_number}{random.randint(1, 99):02d}"
        has_balcony = type_name in ("Balcony", "Mini Suite", "Suite", "Family Suite")
        return {
            "cabin_id": f"cab_{secrets.token_hex(4)}",
            "cabin_number": number,
            "ship_id": ship.get("ship_id"),
            "ship_name": ship.get("name"),
            "deck": deck_number,
            "deck_name": random.choice(["Deck 1", "Deck 2", "Deck 3", "Deck 4", "Deck 5", "Deck 6", "Deck 7", "Deck 8", "Deck 9", "Deck 10"]),
            "side": random.choice(["Port", "Starboard", "Aft", "Forward", "Midship"]),
            "cabin_type": type_name,
            "category": f"{type_name[:2].upper()}{random.randint(1, 9)}",
            "occupancy": occupancy,
            "max_occupancy": occupancy,
            "bed_configuration": random.choice(["Twin beds", "Queen bed", "King bed", "Bunk beds", "Sofa bed + twin"]),
            "size_sqm": round(random.uniform(12, 55), 1),
            "balcony": has_balcony,
            "balcony_size_sqm": round(random.uniform(3, 20), 1) if has_balcony else 0.0,
            "window": type_name not in ("Inside", "Single Studio"),
            "connecting": random.choice([False, False, True]),
            "accessible": random.choice([False, False, False, True]),
            "amenities": random.sample(["Private bathroom", "Mini bar", "Safe", "TV", "Hairdryer", "Coffee machine", "Sofa", "Walk-in closet", "Bathtub", "Butler service"], k=random.randint(4, 8)),
            "price_per_person": round(base_price * random.uniform(0.9, 1.25), 2),
            "price_per_night": round(base_price * random.uniform(0.13, 0.22), 2),
            "currency": "SAR",
            "obstructed_view": random.choice([False, False, False, True]),
            "noise_risk": random.choice(["low", "low", "medium", "high"]),
            "location_note": random.choice(["Near elevator", "Mid-ship", "Near stairs", "Aft facing", "Forward facing", "Quiet area", None]),
            "status": status or random.choice(["available", "available", "available", "booked", "reserved", "occupied", "blocked", "maintenance"]),
        }

    @keyword("Generate Cruise Booking")
    def generate_cruise_booking(self, itinerary=None, cabin=None, lead_guest_name=None, guests_count=None, status=None):
        """Generates a cruise booking with guests, cabin, fare, taxes, deposit and balance.

        Arguments:
        - ``itinerary`` (default ``None``): Optional itinerary value; the default or a generated value is used when omitted.
        - ``cabin`` (default ``None``): Optional cabin value; the default or a generated value is used when omitted.
        - ``lead_guest_name`` (default ``None``): Optional lead guest name override; a realistic value is chosen when omitted.
        - ``guests_count`` (default ``None``): Optional number of guests items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``itinerary_id``, ``itinerary_name``, ``ship_name``, ``sailing_date``, ``nights``, ``cabin_id``, ``cabin_number``, ``cabin_type``, ``lead_guest_name``, ``lead_guest_phone``, ``lead_guest_email``, ``guests_count``, ``guests``, ``fare_per_person``, ``fare_total``, ``taxes_and_fees``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``final_payment_due``, ``loyalty_tier``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Cruise Booking |
        """
        itinerary = itinerary or self.generate_cruise_itinerary()
        cabin = cabin or self.generate_cruise_cabin()
        lead = lead_guest_name or self._person()
        count = int(guests_count) if guests_count is not None else random.randint(1, int(cabin.get("max_occupancy", 2)))
        count = min(count, int(cabin.get("max_occupancy", count)))
        fare_per_person = round(float(cabin.get("price_per_person", 1000)) * (float(itinerary.get("nights", 7)) / 7.0) * random.uniform(0.95, 1.15), 2)
        fare = round(fare_per_person * count, 2)
        taxes = round(float(itinerary.get("taxes_fees_per_person", 500)) * count, 2)
        extras = []
        extras_total = 0.0
        for extra, cost in random.sample([("Drink package", 450), ("WiFi package", 200), ("Shore excursion package", 900), ("Specialty dining", 350), ("Spa package", 400), ("Travel insurance", 280), ("Photos package", 220)], k=random.randint(0, 3)):
            extras.append({"extra": extra, "price": float(cost) * count})
            extras_total += cost * count
        subtotal = round(fare + taxes + extras_total, 2)
        discount = round(fare * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        vat = round((fare - discount) * 0.15, 2) if random.choice([False, True]) else 0.0
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * 0.2, 2)
        paid = min(total, round(deposit + random.choice([0, 0, 0, total * 0.4]), 2))
        guests = [{"name": lead, "type": "Adult", "age": random.randint(25, 72)}]
        for index in range(count - 1):
            age = random.randint(2, 17) if random.random() < 0.25 else random.randint(18, 78)
            guests.append({"name": self._person(), "type": "Child" if age < 18 else "Adult", "age": age})
        return {
            "booking_id": f"crb_{secrets.token_hex(5)}",
            "booking_reference": f"CRZ-{random.randint(100000, 999999)}",
            "itinerary_id": itinerary.get("itinerary_id"),
            "itinerary_name": itinerary.get("name"),
            "ship_name": itinerary.get("ship_name"),
            "sailing_date": itinerary.get("sailing_date"),
            "nights": itinerary.get("nights"),
            "cabin_id": cabin.get("cabin_id"),
            "cabin_number": cabin.get("cabin_number"),
            "cabin_type": cabin.get("cabin_type"),
            "lead_guest_name": lead,
            "lead_guest_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "lead_guest_email": f"guest_{secrets.token_hex(3)}@example.sa",
            "guests_count": count,
            "guests": guests,
            "fare_per_person": fare_per_person,
            "fare_total": fare,
            "taxes_and_fees": taxes,
            "extras": extras,
            "extras_total": round(extras_total, 2),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Installments"]),
            "payment_status": "paid" if paid >= total else ("partial" if paid > 0 else "pending"),
            "final_payment_due": (date.fromisoformat(str(itinerary.get("sailing_date", date.today().isoformat()))[:10]) - timedelta(days=random.choice([7, 30, 60]))).isoformat(),
            "loyalty_tier": random.choice(["None", "Bronze", "Silver", "Gold", "Platinum"]),
            "status": status or random.choice(self.BOOKING_STATUSES),
            "notes": random.choice(["", "Anniversary trip", "Honeymoon booking", "Baby crib required", "Wheelchair accessible cabin needed", "Early check-in requested"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 120))),
        }

    @keyword("Generate Cruise Excursion")
    def generate_cruise_excursion(self, itinerary=None, port=None, excursion_name=None, duration_hours=None, price=None):
        """Generates a shore excursion with port, duration, price, capacity and availability.

        Arguments:
        - ``itinerary`` (default ``None``): Optional itinerary value; the default or a generated value is used when omitted.
        - ``port`` (default ``None``): Optional port override.
        - ``excursion_name`` (default ``None``): Optional excursion name override; a realistic value is chosen when omitted.
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``price`` (default ``None``): Optional price override (SAR).

        Returns:
        Dictionary with keys: ``excursion_id``, ``excursion_code``, ``itinerary_id``, ``itinerary_name``, ``port``, ``name``, ``category``, ``description``, ``duration_hours``, ``price``, ``child_price``, ``currency``, ``capacity``, ``booked``, ``spots_available``, ``min_participants``, ``transport_included``, ``meal_included``, ``guide_language``, ``difficulty``, ``age_restriction``, ``accessible``, ``weather_dependent``, ``meeting_point``, ``cancellable_until_hours``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cruise Excursion |
        """
        itinerary = itinerary or self.generate_cruise_itinerary()
        ports = [d["port"] for d in itinerary.get("days", []) if d.get("port")]
        port = port or (random.choice(ports) if ports else random.choice(self.PORTS[:10]))
        excursion_name = excursion_name or random.choice(self.EXCURSIONS)
        duration = float(duration_hours) if duration_hours is not None else random.choice([2, 3, 4, 6, 8, 10])
        ex_price = round(float(price), 2) if price is not None else round(random.uniform(80, 950), 2)
        cap = random.randint(8, 150)
        booked = random.randint(0, cap)
        return {
            "excursion_id": f"exc_{secrets.token_hex(4)}",
            "excursion_code": f"EXC-{random.randint(1000, 9999)}",
            "itinerary_id": itinerary.get("itinerary_id"),
            "itinerary_name": itinerary.get("name"),
            "port": port,
            "name": f"{port} {excursion_name}",
            "category": random.choice(["Adventure", "Culture", "Nature", "Beach", "Food & Drink", "Shopping", "History", "Family"]),
            "description": f"{duration}-hour guided {excursion_name.lower()} at {port}.",
            "duration_hours": duration,
            "price": ex_price,
            "child_price": round(ex_price * 0.6, 2),
            "currency": "SAR",
            "capacity": cap,
            "booked": booked,
            "spots_available": cap - booked,
            "min_participants": random.choice([4, 6, 10, 15]),
            "transport_included": random.choice([True, True, False]),
            "meal_included": random.choice([False, False, True]),
            "guide_language": random.sample(["Arabic", "English", "French", "German", "Urdu"], k=random.randint(1, 2)),
            "difficulty": random.choice(["Easy", "Easy", "Moderate", "Active"]),
            "age_restriction": random.choice([None, None, "5+", "8+", "12+", "Adults only"]),
            "accessible": random.choice([True, False]),
            "weather_dependent": random.choice([True, False]),
            "meeting_point": random.choice(["Cruise terminal exit", "Theater", "Pier gate", "Shore excursion desk", "Port lobby"]),
            "duration_hours": duration,
            "cancellable_until_hours": random.choice([24, 48, 72]),
            "rating": round(random.uniform(3.8, 5.0), 1),
            "reviews_count": random.randint(0, 600),
            "status": random.choice(["available", "available", "available", "limited", "sold_out", "cancelled", "weather_cancelled"]),
            "notes": random.choice(["", "Bring swimwear", "Walking shoes required", "Passport required", "Not suitable for limited mobility"]),
        }

    @keyword("Generate Onboard Account")
    def generate_onboard_account(self, booking=None, charges_count=None, status=None):
        """Generates an onboard folio/account with charges, credits, balance and payment.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``charges_count`` (default ``None``): Optional number of charges items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``account_id``, ``folio_number``, ``booking_id``, ``booking_reference``, ``lead_guest_name``, ``cabin_number``, ``ship_name``, ``sailing_date``, ``charges``, ``charges_count``, ``total_charges``, ``credits``, ``prepaid_credit``, ``balance_due``, ``currency``, ``credit_limit``, ``card_on_file``, ``settlement_method``, ``settled``, ``settled_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Onboard Account |
        """
        booking = booking or self.generate_cruise_booking()
        count = int(charges_count) if charges_count is not None else random.randint(2, 8)
        charge_pool = [("Specialty restaurant", 180), ("Spa treatment", 350), ("Drinks package", 450), ("Shore excursion", 320), ("Photo package", 220), ("Laundry", 90), ("WiFi day pass", 60), ("Onboard shop", 140), ("Casino", 500), ("Room service", 55), ("Gratuities", 400)]
        lines = []
        charges = 0.0
        for name, base in random.sample(charge_pool, k=min(count, len(charge_pool))):
            qty = random.randint(1, 3)
            amount = round(base * qty * random.uniform(0.9, 1.15), 2)
            charges += amount
            lines.append({"date": (date.today() - timedelta(days=random.randint(0, 7))).isoformat(), "description": name, "quantity": qty, "amount": amount, "venue": random.choice(["Main Dining", "Specialty Bistro", "Spa", "Shore Desk", "Photo Gallery", "Bar", "Shop", "Casino", "Reception"])})
        credits = round(random.uniform(0, 600), 2) if random.random() < 0.5 else 0.0
        pre_paid = round(random.uniform(0, 1200), 2) if random.random() < 0.4 else 0.0
        balance = round(charges - credits - pre_paid, 2)
        return {
            "account_id": f"oba_{secrets.token_hex(4)}",
            "folio_number": f"FOL-{random.randint(100000, 999999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "lead_guest_name": booking.get("lead_guest_name"),
            "cabin_number": booking.get("cabin_number"),
            "ship_name": booking.get("ship_name"),
            "sailing_date": booking.get("sailing_date"),
            "charges": lines,
            "charges_count": len(lines),
            "total_charges": round(charges, 2),
            "credits": credits,
            "prepaid_credit": pre_paid,
            "balance_due": balance,
            "currency": "SAR",
            "credit_limit": round(random.choice([500, 1000, 2000, 3000]), 2),
            "card_on_file": random.choice([True, True, False]),
            "settlement_method": random.choice(["Card on file", "Cash at reception", "Mada", "Bank transfer"]),
            "settled": balance <= 0 or random.choice([False, True]),
            "settled_at": self._iso(self._now() - timedelta(hours=random.randint(1, 24))) if balance <= 0 else None,
            "status": status or ("settled" if balance <= 0 else random.choice(["open", "open", "open", "pending_payment", "disputed", "closed"])),
            "notes": random.choice(["", "Gratuities prepaid", "Birthday credit applied", "Guest disputes mini bar charge", "Final folio emailed"]),
        }

    @keyword("Generate Cruise Review")
    def generate_cruise_review(self, ship=None, itinerary=None, customer_name=None, rating=None):
        """Generates a cruise review with category ratings, comment, recommendation and response.

        Arguments:
        - ``ship`` (default ``None``): Optional ship value; the default or a generated value is used when omitted.
        - ``itinerary`` (default ``None``): Optional itinerary value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``rating`` (default ``None``): Optional review/test rating override.

        Returns:
        Dictionary with keys: ``review_id``, ``ship_id``, ``ship_name``, ``cruise_line``, ``itinerary_id``, ``itinerary_name``, ``customer_name``, ``rating``, ``cabin_rating``, ``food_rating``, ``service_rating``, ``entertainment_rating``, ``value_rating``, ``comment``, ``recommended``, ``would_sail_again``, ``sailed_date``, ``cabin_type``, ``travel_party``, ``verified_booking``, ``helpful_count``, ``created_at``, ``cruise_line_response``, ``status``.

        Example:
        | ${result}= | Generate Cruise Review |
        """
        ship = ship or self.generate_cruise_ship()
        rating = int(rating) if rating is not None else random.choice([2, 3, 4, 4, 5, 5, 5])
        comments = {
            1: ["Poor service and unclean cabin.", "Disappointing ports and bad food."],
            2: ["Cabin was smaller than expected.", "Embarkation took too long."],
            3: ["Good itinerary but average food.", "Nice ship, service inconsistent."],
            4: ["Great cruise and friendly crew!", "Lovely itinerary, would sail again.", "Excellent cabin and dining."],
            5: ["Unforgettable holiday!", "Best cruise ever, superb service!", "Amazing ship and excursions!"],
        }
        return {
            "review_id": f"crv_{secrets.token_hex(4)}",
            "ship_id": ship.get("ship_id"),
            "ship_name": ship.get("name"),
            "cruise_line": ship.get("cruise_line"),
            "itinerary_id": (itinerary or {}).get("itinerary_id"),
            "itinerary_name": (itinerary or {}).get("name"),
            "customer_name": customer_name or self._person(),
            "rating": rating,
            "cabin_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "food_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "service_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "entertainment_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "value_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "comment": random.choice(comments.get(rating, comments[4])),
            "recommended": rating >= 4,
            "would_sail_again": rating >= 3,
            "sailed_date": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "cabin_type": random.choice([c[0] for c in self.CABIN_TYPES]),
            "travel_party": random.choice(["Couple", "Family", "Solo", "Group", "Friends"]),
            "verified_booking": random.choice([True, True, False]),
            "helpful_count": random.randint(0, 300),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 60))),
            "cruise_line_response": random.choice([None, None, "Thank you for sailing with us!", "We are sorry for the experience and will review it."]),
            "status": random.choice(["published", "published", "pending_moderation", "hidden"]),
        }
