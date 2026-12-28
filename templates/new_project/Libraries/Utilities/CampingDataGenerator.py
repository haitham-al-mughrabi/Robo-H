import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CampingDataGenerator:
    """
    Robot Framework library for camping/outdoor test data: campsites, campers,
    reservations, gear rentals, camping permits, trail routes and weather
    advisories.

    Examples:
    | ${campsite}= | Generate Campsite | campsite_type="Tent Pitch" |
    | ${reservation}= | Generate Camping Reservation | campsite=${campsite} |
    | ${gear}= | Generate Camping Gear Rental | item="Tent" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CAMPSITE_TYPES = ["Tent Pitch", "RV Site", "Cabin", "Glamping Tent", "Desert Camp", "Mountain Camp", "Beach Camp", "Group Camp", "Car Camping", "Backcountry"]
    AMENITIES = ["Water tap", "Electricity", "Fire pit", "BBQ grill", "Shaded canopy", "Picnic table", "Toilet", "Shower", "WiFi", "Waste bin", "Playground", "Parking"]
    GEAR_ITEMS = [
        ("Tent 4-Person", 120), ("Tent 8-Person", 220), ("Sleeping Bag", 60), ("Air Mattress", 80),
        ("Camping Chair", 35), ("Cooler Box", 70), ("Portable Stove", 65), ("Gas Cylinder", 45),
        ("Lantern", 30), ("Headlamp", 25), ("BBQ Grill", 110), ("Camping Table", 55),
        ("Hiking Backpack", 90), ("First Aid Kit", 40), ("Firewood Bundle", 50), ("Power Station", 180),
    ]
    RESERVATION_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "checked_out", "completed", "cancelled", "no_show"]
    TRAIL_DIFFICULTIES = ["Easy", "Moderate", "Hard", "Strenuous", "Expert"]
    ALERT_TYPES = ["Heat Warning", "Flash Flood Watch", "Strong Wind", "Dust Storm", "Rain", "Low Visibility", "Fire Ban", "Cold Night", "Sandstorm"]
    CITIES = ["Riyadh", "AlUla", "Abha", "Taif", "Jeddah", "Dammam", "Tabuk", "Hail", "NEOM"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CampingDataGenerator.FIRST_NAMES)} {random.choice(CampingDataGenerator.LAST_NAMES)}"

    @keyword("Get Campsite Types")
    def get_campsite_types(self):
        """Returns supported campsite types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Campsite Types |
        """
        return list(self.CAMPSITE_TYPES)

    @keyword("Get Camping Gear Items")
    def get_camping_gear_items(self):
        """Returns supported rental gear items with daily prices.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``item``, ``daily_price``, ``currency``.

        Example:
        | ${values}= | Get Camping Gear Items |
        """
        return [{"item": name, "daily_price": price, "currency": "SAR"} for name, price in self.GEAR_ITEMS]

    @keyword("Generate Campsite")
    def generate_campsite(self, name=None, campsite_type=None, city=None, capacity=None, price_per_night=None, status=None):
        """Generates a campsite with capacity, amenities, pricing, coordinates and rules.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``campsite_type`` (default ``None``): Optional campsite type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``price_per_night`` (default ``None``): Optional price per night value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``campsite_id``, ``campsite_code``, ``name``, ``campsite_type``, ``city``, ``region``, ``address``, ``latitude``, ``longitude``, ``altitude_m``, ``capacity_people``, ``capacity_tents``, ``capacity_vehicles``, ``area_sqm``, ``amenities``, ``has_electricity``, ``has_water``, ``has_toilets``, ``has_showers``, ``wifi_available``, ``pet_friendly``, ``family_section``, ``accessible``, ``isolation_level``, ``price_per_night``, ``weekend_price``, ``currency``, ``deposit``, ``check_in_time``, ``check_out_time``, ``quiet_hours_start``, ``quiet_hours_end``, ``campfire_allowed``, ``bbq_allowed``, ``generators_allowed``, ``rating``, ``reviews_count``, ``owner_name``, ``owner_phone``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Campsite |
        """
        campsite_type = campsite_type or random.choice(self.CAMPSITE_TYPES)
        if campsite_type not in self.CAMPSITE_TYPES:
            raise ValueError(f"Unsupported campsite_type '{campsite_type}'")
        city = city or random.choice(self.CITIES)
        cap = int(capacity) if capacity is not None else random.choice([2, 4, 4, 6, 8, 12, 20, 50])
        nightly = round(float(price_per_night), 2) if price_per_night is not None else round(random.uniform(80, 1800), 2)
        return {
            "campsite_id": f"camp_{secrets.token_hex(4)}",
            "campsite_code": f"CS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name or f"{city} {random.choice(['Oasis', 'Mountain', 'Valley', 'Desert', 'Starlight', 'Wadi', 'Sunset'])} {campsite_type}",
            "campsite_type": campsite_type,
            "city": city,
            "region": random.choice(["Riyadh", "AlUla", "Asir", "Makkah", "Tabuk", "Hail", "Eastern Province"]),
            "address": f"{city} - {random.choice(['Desert Road', 'Mountain Road', 'Valley Entrance', 'Coastal Road'])}",
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "altitude_m": random.randint(10, 2200),
            "capacity_people": cap,
            "capacity_tents": max(1, cap // 2),
            "capacity_vehicles": random.randint(1, 15),
            "area_sqm": random.randint(50, 2500),
            "amenities": random.sample(self.AMENITIES, k=random.randint(3, 8)),
            "has_electricity": "Electricity" in random.sample(self.AMENITIES, k=1) or random.choice([True, False]),
            "has_water": random.choice([True, True, False]),
            "has_toilets": random.choice([True, True, False]),
            "has_showers": random.choice([True, False]),
            "wifi_available": random.choice([False, False, True]),
            "pet_friendly": random.choice([True, True, False]),
            "family_section": random.choice([True, False]),
            "accessible": random.choice([True, False]),
            "isolation_level": random.choice(["Private", "Semi-private", "Shared area", "Group zone"]),
            "price_per_night": nightly,
            "weekend_price": round(nightly * random.uniform(1.1, 1.5), 2),
            "currency": "SAR",
            "deposit": round(nightly * random.choice([0, 0.25, 0.5]), 2),
            "check_in_time": random.choice(["12:00", "14:00", "15:00"]),
            "check_out_time": random.choice(["11:00", "12:00", "13:00"]),
            "quiet_hours_start": "23:00",
            "quiet_hours_end": "07:00",
            "campfire_allowed": random.choice([True, True, False]),
            "bbq_allowed": random.choice([True, True, False]),
            "generators_allowed": random.choice([False, False, True]),
            "rating": round(random.uniform(3.8, 5.0), 1),
            "reviews_count": random.randint(5, 900),
            "owner_name": self._person(),
            "owner_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "status": status or random.choice(["available", "available", "available", "booked", "closed", "maintenance"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Camping Reservation")
    def generate_camping_reservation(self, customer_name=None, campsite=None, check_in_days=None, nights=None, guests=None, status=None):
        """Generates a camping reservation with dates, guests, add-ons, deposit and totals.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``campsite`` (default ``None``): Optional campsite value; the default or a generated value is used when omitted.
        - ``check_in_days`` (default ``None``): Optional day offset/value for check in days; derived from today when omitted.
        - ``nights`` (default ``None``): Optional nights value; the default or a generated value is used when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``reservation_id``, ``confirmation_number``, ``customer_name``, ``customer_phone``, ``campsite_id``, ``campsite_name``, ``campsite_type``, ``city``, ``check_in_date``, ``check_in_time``, ``check_out_date``, ``check_out_time``, ``nights``, ``guests``, ``adults``, ``children``, ``vehicles``, ``tents``, ``pets``, ``rate_per_night``, ``base_total``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``arrival_method``, ``special_requests``, ``emergency_contact``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Camping Reservation |
        """
        campsite = campsite or self.generate_campsite()
        check_in = date.today() + timedelta(days=int(check_in_days) if check_in_days is not None else random.choice([0, 1, 2, 3, 5, 7, 14, 30]))
        stay_nights = int(nights) if nights is not None else random.choice([1, 1, 2, 2, 3, 4, 7])
        guests = int(guests) if guests is not None else random.randint(1, int(campsite.get("capacity_people", 4)))
        check_out = check_in + timedelta(days=stay_nights)
        is_weekend = check_in.weekday() in (4, 5)
        rate = float(campsite.get("weekend_price", campsite.get("price_per_night", 200))) if is_weekend else float(campsite.get("price_per_night", 200))
        base = round(rate * stay_nights, 2)
        extras = []
        extras_total = 0.0
        for extra, cost in random.sample([("Extra tent", 60), ("Firewood", 50), ("BBQ grill rental", 110), ("Extra vehicle", 30), ("Pet fee", 50), ("Late checkout", 40), ("Guided hike", 150), ("Breakfast basket", 90)], k=random.randint(0, 3)):
            extras.append({"extra": extra, "price": float(cost)})
            extras_total += cost
        subtotal = round(base + extras_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        deposit = round(subtotal * 0.25, 2)
        now = self._now()
        return {
            "reservation_id": f"crsv_{secrets.token_hex(5)}",
            "confirmation_number": f"CAMP-{check_in.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "campsite_id": campsite.get("campsite_id"),
            "campsite_name": campsite.get("name"),
            "campsite_type": campsite.get("campsite_type"),
            "city": campsite.get("city"),
            "check_in_date": check_in.isoformat(),
            "check_in_time": campsite.get("check_in_time", "14:00"),
            "check_out_date": check_out.isoformat(),
            "check_out_time": campsite.get("check_out_time", "12:00"),
            "nights": stay_nights,
            "guests": guests,
            "adults": max(1, guests - random.randint(0, min(guests - 1, 3))),
            "children": random.randint(0, min(guests - 1, 4)) if guests > 1 else 0,
            "vehicles": random.randint(1, 4),
            "tents": max(1, (guests + 3) // 4),
            "pets": random.choice([0, 0, 0, 1]),
            "rate_per_night": rate,
            "base_total": base,
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": round(subtotal - discount + vat, 2),
            "deposit_paid": deposit,
            "balance_due": round(subtotal - discount + vat - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Bank Transfer", "Cash on arrival"]),
            "payment_status": random.choice(["paid", "paid", "deposit_paid", "pending"]),
            "arrival_method": random.choice(["Own car", "4x4", "Camper van", "Motorcycle", "Tour bus"]),
            "special_requests": random.choice(["", "Shaded spot", "Near toilets", "Quiet corner", "Extra table", "Late arrival after 10 PM"]),
            "emergency_contact": f"{self._person()} - +9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "status": status or random.choice(self.RESERVATION_STATUSES),
            "created_at": self._iso(now - timedelta(hours=random.randint(1, 240))),
        }

    @keyword("Generate Camping Gear Rental")
    def generate_camping_gear_rental(self, customer_name=None, items=None, pickup_days_from_now=None, days=None, status=None):
        """Generates a camping gear rental with item lines, deposit, total and return.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``items`` (default ``None``): List of item texts/values to process.
        - ``pickup_days_from_now`` (default ``None``): Optional day offset from today for the pickup date.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``customer_name``, ``customer_phone``, ``pickup_date``, ``pickup_at``, ``return_date``, ``days``, ``items``, ``items_count``, ``total_units``, ``subtotal``, ``deposit``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``pickup_branch``, ``delivery_to_campsite``, ``delivery_fee``, ``condition_on_pickup``, ``damage_reported``, ``damage_notes``, ``deposit_refunded``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Camping Gear Rental |
        """
        customer_name = customer_name or self._person()
        start = date.today() + timedelta(days=int(pickup_days_from_now) if pickup_days_from_now is not None else random.choice([0, 1, 2, 3, 5, 7]))
        days_count = int(days) if days is not None else random.choice([1, 2, 3, 4, 7])
        if items:
            item_names = [item[0] if isinstance(item, (list, tuple)) else str(item) for item in items]
        else:
            item_names = [item[0] for item in random.sample(self.GEAR_ITEMS, k=random.randint(2, 5))]
        lines = []
        subtotal = 0.0
        for name in item_names:
            found = next((item for item in self.GEAR_ITEMS if name.lower() in item[0].lower()), None) or (name, round(random.uniform(20, 200), 2))
            qty = random.randint(1, 3)
            line = round(found[1] * qty * days_count, 2)
            subtotal += line
            lines.append({"item_name": found[0], "quantity": qty, "daily_price": float(found[1]), "days": days_count, "line_total": line})
        subtotal = round(subtotal, 2)
        deposit = round(subtotal * 0.25, 2)
        vat = round(subtotal * 0.15, 2)
        pickup_at = self._iso(datetime(start.year, start.month, start.day, random.randint(8, 18), 0, tzinfo=timezone.utc))
        return {
            "rental_id": f"cgr_{secrets.token_hex(5)}",
            "rental_number": f"GEAR-{start.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "pickup_date": start.isoformat(),
            "pickup_at": pickup_at,
            "return_date": (start + timedelta(days=days_count)).isoformat(),
            "days": days_count,
            "items": lines,
            "items_count": len(lines),
            "total_units": sum(l["quantity"] for l in lines),
            "subtotal": subtotal,
            "deposit": deposit,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "pending", "partial"]),
            "pickup_branch": random.choice(["Riyadh Main Store", "AlUla Rental Hub", "Abha Store", "Jeddah Corniche Kiosk", "Camp Gate Pickup"]),
            "delivery_to_campsite": random.choice([True, False]),
            "delivery_fee": round(random.uniform(0, 80), 2) if random.random() < 0.4 else 0.0,
            "condition_on_pickup": random.choice(["good", "good", "new", "used"]),
            "damage_reported": random.choice([False, False, False, True]),
            "damage_notes": random.choice([None, None, "Tent zipper damaged", "Missing peg", "Cooler lid cracked", "Lantern scratched"]),
            "deposit_refunded": random.choice([True, True, False]),
            "status": status or random.choice(["reserved", "reserved", "picked_up", "in_use", "returned", "returned", "late", "cancelled"]),
            "notes": random.choice(["", "Customer needs setup instructions", "Include spare pegs", "Return before 6 PM", "Group rental"]),
        }

    @keyword("Generate Camping Permit")
    def generate_camping_permit(self, applicant_name=None, area_name=None, permit_type=None, start_days_from_now=None, nights=None, status=None):
        """Generates a camping/wilderness permit with area, dates, rules, fee and status.

        Arguments:
        - ``applicant_name`` (default ``None``): Optional applicant name override; a realistic value is chosen when omitted.
        - ``area_name`` (default ``None``): Optional area name override; a realistic value is chosen when omitted.
        - ``permit_type`` (default ``None``): Optional permit type override; a realistic value is chosen when omitted.
        - ``start_days_from_now`` (default ``None``): Optional day offset/value for start days from now; derived from today when omitted.
        - ``nights`` (default ``None``): Optional nights value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``applicant_name``, ``applicant_id``, ``applicant_phone``, ``area_name``, ``permit_type``, ``start_date``, ``end_date``, ``nights``, ``group_size``, ``vehicles_count``, ``fee_per_person``, ``total_fee``, ``currency``, ``payment_status``, ``rules``, ``emergency_contact_required``, ``gps_tracking_required``, ``guide_required``, ``fire_allowed``, ``issued_date``, ``issued_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Camping Permit |
        """
        area_name = area_name or random.choice(["AlUla Desert Reserve", "Edge of the World", "Asir Highlands", "Wadi Disah", "Empty Quarter", "Red Sea Coast", "Taif Mountains", "Hail Desert"])
        permit_type = permit_type or random.choice(["Overnight Camping", "Day Visit", "Group Camping", "Backcountry Camping", "Off-Road Camping", "Photography Permit"])
        start = date.today() + timedelta(days=int(start_days_from_now) if start_days_from_now is not None else random.choice([1, 2, 3, 5, 7, 14, 30]))
        stay_nights = int(nights) if nights is not None else random.choice([1, 1, 2, 3])
        end = start + timedelta(days=stay_nights)
        fee_per_person = round(random.uniform(0, 80), 2)
        people = random.randint(1, 30)
        fee = round(fee_per_person * people, 2)
        return {
            "permit_id": f"cpm_{secrets.token_hex(4)}",
            "permit_number": f"PERM-{start.year}-{random.randint(100000, 999999)}",
            "applicant_name": applicant_name or self._person(),
            "applicant_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "applicant_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "area_name": area_name,
            "permit_type": permit_type,
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "nights": stay_nights,
            "group_size": people,
            "vehicles_count": random.randint(1, 10),
            "fee_per_person": fee_per_person,
            "total_fee": fee,
            "currency": "SAR",
            "payment_status": random.choice(["paid", "paid", "pending"]),
            "rules": random.sample(["Carry all trash out", "No open fire during fire ban", "Camp at least 100m from water source", "No drones without separate permit", "Keep noise low after 10 PM", "Do not disturb wildlife", "Drive only on marked tracks"], k=random.randint(2, 4)),
            "emergency_contact_required": True,
            "gps_tracking_required": random.choice([False, False, True]),
            "guide_required": permit_type == "Backcountry Camping" and random.choice([True, False]),
            "fire_allowed": random.choice([True, False]),
            "issued_date": (date.today() - timedelta(days=random.randint(0, 10))).isoformat(),
            "issued_by": random.choice(["Nature Reserve Authority", "Ministry of Tourism", "Municipal Authority", "Saudi Wildlife Authority"]),
            "status": status or random.choice(["submitted", "approved", "approved", "active", "expired", "rejected", "cancelled"]),
            "notes": random.choice(["", "Group leader responsible", "Bring ID for all members", "Check weather before departure"]),
        }

    @keyword("Generate Hiking Trail")
    def generate_hiking_trail(self, name=None, city=None, difficulty=None, distance_km=None, elevation_gain_m=None):
        """Generates a hiking trail with distance, elevation, duration, difficulty and features.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``difficulty`` (default ``None``): Optional difficulty value; the default or a generated value is used when omitted.
        - ``distance_km`` (default ``None``): Optional distance km value; the default or a generated value is used when omitted.
        - ``elevation_gain_m`` (default ``None``): Optional elevation gain m value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``trail_id``, ``trail_code``, ``name``, ``city``, ``region``, ``difficulty``, ``trail_type``, ``distance_km``, ``elevation_gain_m``, ``elevation_loss_m``, ``min_elevation_m``, ``max_elevation_m``, ``estimated_duration_minutes``, ``surface``, ``route_marked``, ``water_available``, ``shade_percent``, ``best_season``, ``sun_exposure``, ``mobile_signal``, ``features``, ``start_coordinates``, ``parking_available``, ``toilets_at_start``, ``family_friendly``, ``pet_friendly``, ``permit_required``, ``status``, ``rating``, ``lat``, ``lon``.

        Example:
        | ${result}= | Generate Hiking Trail |
        """
        difficulty = difficulty or random.choice(self.TRAIL_DIFFICULTIES)
        if difficulty not in self.TRAIL_DIFFICULTIES:
            difficulty = "Moderate"
        city = city or random.choice(self.CITIES)
        distance = round(float(distance_km), 1) if distance_km is not None else round(random.uniform(1.5, 28.0), 1)
        gain = int(elevation_gain_m) if elevation_gain_m is not None else random.randint(20, 1800)
        pace = {"Easy": 3.5, "Moderate": 3.0, "Hard": 2.5, "Strenuous": 2.0, "Expert": 1.6}.get(difficulty, 2.5)
        duration_min = max(20, int(distance / pace * 60 + gain / 10))
        return {
            "trail_id": f"trl_{secrets.token_hex(4)}",
            "trail_code": f"TR-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name or f"{city} {random.choice(['Ridge', 'Wadi', 'Summit', 'Oasis', 'Canyon', 'Valley', 'Crater'])} Trail",
            "city": city,
            "region": random.choice(["Riyadh", "AlUla", "Asir", "Makkah", "Tabuk", "Hail"]),
            "difficulty": difficulty,
            "trail_type": random.choice(["Loop", "Out-and-back", "Point-to-point", "Connector"]),
            "distance_km": distance,
            "elevation_gain_m": gain,
            "elevation_loss_m": max(0, gain - random.randint(-100, 100)),
            "min_elevation_m": random.randint(150, 1400),
            "max_elevation_m": random.randint(300, 2800),
            "estimated_duration_minutes": duration_min,
            "surface": random.choice(["Rocky", "Sandy", "Gravel", "Mixed", "Paved path", "Boardwalk"]),
            "route_marked": random.choice([True, True, False]),
            "water_available": random.choice([False, False, True]),
            "shade_percent": random.randint(0, 80),
            "best_season": random.choice(["Oct-Mar", "Nov-Feb", "All Year", "Spring", "Winter"]),
            "sun_exposure": random.choice(["High", "Medium", "Low"]),
            "mobile_signal": random.choice(["Good", "Patchy", "None"]),
            "features": random.sample(["Panoramic viewpoint", "Natural pool", "Cave", "Rock formations", "Palm grove", "Historic ruins", "Waterfall", "Wildlife"], k=random.randint(2, 5)),
            "start_coordinates": {"lat": round(random.uniform(18.0, 30.0), 5), "lon": round(random.uniform(35.0, 50.0), 5)},
            "parking_available": random.choice([True, True, False]),
            "toilets_at_start": random.choice([True, False]),
            "family_friendly": difficulty in ("Easy", "Moderate") and random.choice([True, False]),
            "pet_friendly": random.choice([True, False]),
            "permit_required": difficulty in ("Strenuous", "Expert") or random.choice([False, False, True]),
            "status": random.choice(["open", "open", "open", "closed", "weather_closed", "maintenance"]),
            "rating": round(random.uniform(3.8, 5.0), 1),
        }

    @keyword("Generate Camping Weather Advisory")
    def generate_camping_weather_advisory(self, city=None, campsite=None, alert_type=None, days_ahead=None):
        """Generates a camping weather advisory with temperatures, wind, alert level and advice.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``campsite`` (default ``None``): Optional campsite value; the default or a generated value is used when omitted.
        - ``alert_type`` (default ``None``): Optional alert type override; a realistic value is chosen when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``advisory_id``, ``title``, ``city``, ``campsite_id``, ``advisory_date``, ``alert_type``, ``severity``, ``day_temperature_c``, ``night_temperature_c``, ``feels_like_c``, ``wind_speed_kmh``, ``wind_gust_kmh``, ``wind_direction``, ``humidity_percent``, ``rain_probability_percent``, ``visibility_km``, ``uv_index``, ``sunrise``, ``sunset``, ``fire_risk``, ``advice``, ``campfire_allowed``, ``recommended_to_camp``, ``valid_until``.

        Example:
        | ${result}= | Generate Camping Weather Advisory |
        """
        city = city or (campsite or {}).get("city") or random.choice(self.CITIES)
        alert_type = alert_type or random.choice(self.ALERT_TYPES)
        if alert_type not in self.ALERT_TYPES:
            alert_type = random.choice(self.ALERT_TYPES)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 0, 1, 2, 3, 5]))
        night_temp = random.randint(2, 26)
        day_temp = night_temp + random.randint(6, 22)
        wind = random.randint(5, 65)
        return {
            "advisory_id": f"cwa_{secrets.token_hex(4)}",
            "title": f"{alert_type} for {city}",
            "city": city,
            "campsite_id": (campsite or {}).get("campsite_id"),
            "advisory_date": day.isoformat(),
            "alert_type": alert_type,
            "severity": random.choice(["advisory", "watch", "warning", "severe"]),
            "day_temperature_c": day_temp,
            "night_temperature_c": night_temp,
            "feels_like_c": night_temp - random.randint(0, 5),
            "wind_speed_kmh": wind,
            "wind_gust_kmh": wind + random.randint(5, 35),
            "wind_direction": random.choice(["N", "NE", "E", "SE", "S", "SW", "W", "NW"]),
            "humidity_percent": random.randint(10, 85),
            "rain_probability_percent": random.randint(0, 90) if alert_type in ("Rain", "Flash Flood Watch") else random.randint(0, 20),
            "visibility_km": round(random.uniform(0.5, 15.0), 1) if alert_type in ("Dust Storm", "Sandstorm", "Low Visibility") else round(random.uniform(8.0, 25.0), 1),
            "uv_index": random.randint(1, 11),
            "sunrise": random.choice(["05:30", "05:45", "06:00", "06:15"]),
            "sunset": random.choice(["17:50", "18:05", "18:20", "18:35"]),
            "fire_risk": random.choice(["low", "moderate", "high", "extreme"]) if alert_type == "Fire Ban" else random.choice(["low", "moderate", "high"]),
            "advice": random.choice(["Bring extra water and sun protection", "Secure tents and loose items", "Avoid valleys and low ground", "Camp on high ground", "Bring warm layers for the night", "No open fires allowed", "Check road conditions before departure"]),
            "campfire_allowed": alert_type not in ("Fire Ban", "Strong Wind", "Dust Storm"),
            "recommended_to_camp": alert_type not in ("Flash Flood Watch", "Severe Sandstorm", "Dust Storm") or random.choice([False, True]),
            "valid_until": self._iso(self._now() + timedelta(hours=random.choice([6, 12, 24, 48]))),
        }
