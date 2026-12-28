import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class WaterParkDataGenerator:
    """
    Robot Framework library for water-park test data: parks, slides, visitors,
    ticket bookings, cabana bookings, locker rentals, memberships and party
    bookings.

    Examples:
    | ${park}= | Generate Water Park | city=Riyadh |
    | ${slide}= | Generate Water Park Slide | park=${park} |
    | ${booking}= | Generate Water Park Ticket Booking | park=${park} | visitor=${visitor} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SLIDE_TYPES = ["Body Slide", "Tube Slide", "Raft Slide", "Funnel Slide", "Bowl Slide", "Speed Slide", "Wave Slide", "Kids Slide", "Drop Slide", "Racing Slide", "Family Slide", "Boomerang Slide"]
    ATTRACTION_TYPES = ["Wave Pool", "Lazy River", "Kids Splash Pad", "Toddler Pool", "Infinity Pool", "Family Pool", "Activity Pool", "Wading Pool", "Surf Simulator", "Aqua Play Structure", "Adventure Lagoon", "Hot Tub"]
    CABANA_TYPES = ["Standard Cabana", "Premium Cabana", "Family Cabana", "VIP Cabana", "Poolside Daybed", "Sun Lounger Set", "Private Gazebo", "Floating Cabana"]
    VISITOR_TYPES = ["Adult", "Child", "Toddler", "Family", "Group", "Student", "Corporate", "VIP"]
    TICKET_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "inside", "completed", "completed", "cancelled", "no_show"]
    MEMBERSHIP_TIERS = ["Basic", "Silver", "Gold", "VIP", "Family", "Student", "Summer Pass", "Annual Pass"]
    HEALTH_RESTRICTIONS = ["None", "None", "None", "Heart condition", "Pregnancy", "Recent surgery", "Neck or back injury", "Epilepsy", "Height restriction"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    PARK_NAMES = ["Aqua Oasis", "Splash Kingdom", "Blue Wave Water Park", "Coral Bay", "Water World", "Splash City", "Desert Springs", "Aqua Adventure"]
    SLIDE_NAMES = ["The Cyclone", "Tornado Twist", "Pirate Plunge", "Dragon Drop", "Jungle Rush", "Blue Comet", "Lazy Lagoon", "Mega Funnel", "Crocodile Creek", "Hurricane Alley"]
    THEMES = ["Tropical", "Ocean", "Jungle", "Pirate", "Desert Oasis", "Space", "Mermaid", "Candy", "Hawaiian"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(WaterParkDataGenerator.FIRST_NAMES)} {random.choice(WaterParkDataGenerator.LAST_NAMES)}"

    @keyword("Get Water Park Slide Types")
    def get_water_park_slide_types(self):
        """Returns supported water park slide types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Water Park Slide Types |
        """
        return list(self.SLIDE_TYPES)

    @keyword("Get Water Park Attraction Types")
    def get_water_park_attraction_types(self):
        """Returns supported water park attraction types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Water Park Attraction Types |
        """
        return list(self.ATTRACTION_TYPES)

    @keyword("Generate Water Park")
    def generate_water_park(self, name=None, city=None, status=None):
        """Generates a water park with slides, pools, capacities, pricing, facilities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``park_id``, ``park_code``, ``name``, ``owner_name``, ``park_manager``, ``lifeguard_chief``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``theme``, ``opened_year``, ``area_sqm``, ``daily_capacity``, ``slides_count``, ``slide_types``, ``attractions_count``, ``attractions``, ``pools_count``, ``wave_pool``, ``lazy_river_length_m``, ``kids_area``, ``toddler_area``, ``lifeguards_count``, ``lifeguards_certified``, ``first_aid_clinic``, ``cabanas_count``, ``vip_cabanas_count``, ``sun_loungers_count``, ``lockers_count``, ``changing_rooms``, ``showers``, ``prayer_room``, ``restaurants_count``, ``cafes_count``, ``snack_kiosks``, ``gift_shop``, ``towel_rental``, ``life_jacket_rental``, ``towel_rental_price``, ``life_jacket_price``, ``locker_price``, ``cabana_price_from``, ``adult_ticket_price``, ``child_ticket_price``, ``toddler_ticket_price``, ``family_package_price``, ``vip_package_price``, ``party_package_price``, ``membership_price``, ``currency``, ``height_min_slides_cm``, ``weight_max_slides_kg``, ``heating_pool``, ``summer_only``, ``night_swimming``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``parking_spaces``, ``wheelchair_accessible``, ``staff_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Park |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.PARK_NAMES)} {city}"
        return {
            "park_id": f"wtpk_{secrets.token_hex(4)}",
            "park_code": f"WP-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "park_manager": self._person(),
            "lifeguard_chief": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@waterpark.example.sa",
            "website": f"https://www.waterpark_{secrets.token_hex(2)}.example.sa",
            "theme": random.choice(self.THEMES),
            "opened_year": random.randint(2005, 2024),
            "area_sqm": round(random.uniform(5000, 150000), 1),
            "daily_capacity": random.randint(1000, 12000),
            "slides_count": random.randint(4, 30),
            "slide_types": random.sample(self.SLIDE_TYPES, k=random.randint(4, 9)),
            "attractions_count": random.randint(3, 15),
            "attractions": random.sample(self.ATTRACTION_TYPES, k=random.randint(4, 9)),
            "pools_count": random.randint(2, 10),
            "wave_pool": random.choice([True, True, False]),
            "lazy_river_length_m": random.randint(0, 450) if random.choice([False, True]) else 0,
            "kids_area": random.choice([True, True, False]),
            "toddler_area": random.choice([True, True, False]),
            "lifeguards_count": random.randint(10, 150),
            "lifeguards_certified": True,
            "first_aid_clinic": random.choice([True, True, False]),
            "cabanas_count": random.randint(0, 80),
            "vip_cabanas_count": random.randint(0, 20),
            "sun_loungers_count": random.randint(100, 1000),
            "lockers_count": random.randint(100, 1200),
            "changing_rooms": True,
            "showers": True,
            "prayer_room": random.choice([True, True, False]),
            "restaurants_count": random.randint(0, 6),
            "cafes_count": random.randint(0, 5),
            "snack_kiosks": random.randint(1, 12),
            "gift_shop": random.choice([True, True, False]),
            "towel_rental": random.choice([True, True, False]),
            "life_jacket_rental": random.choice([True, True, False]),
            "towel_rental_price": round(random.uniform(10, 35), 2),
            "life_jacket_price": round(random.uniform(10, 30), 2),
            "locker_price": round(random.uniform(15, 40), 2),
            "cabana_price_from": round(random.uniform(150, 900), 2),
            "adult_ticket_price": round(random.uniform(120, 260), 2),
            "child_ticket_price": round(random.uniform(70, 170), 2),
            "toddler_ticket_price": round(random.uniform(0, 80), 2),
            "family_package_price": round(random.uniform(350, 800), 2),
            "vip_package_price": round(random.uniform(600, 1800), 2),
            "party_package_price": round(random.uniform(800, 4500), 2),
            "membership_price": round(random.uniform(600, 2800), 2),
            "currency": "SAR",
            "height_min_slides_cm": random.choice([100, 110, 120, 130, 140]),
            "weight_max_slides_kg": random.choice([100, 110, 120, 140]),
            "heating_pool": random.choice([False, False, True]),
            "summer_only": random.choice([False, False, True]),
            "night_swimming": random.choice([False, False, True]),
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "parking_spaces": random.randint(100, 1200),
            "wheelchair_accessible": random.choice([True, True, False]),
            "staff_count": random.randint(50, 500),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 5000),
            "opening_hours": random.choice(["09:00-18:00", "10:00-19:00", "09:00-21:00", "08:00-20:00", "10:00-22:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "seasonal", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Best wave pool in city", "Family favorite", "New slide tower", "Night swimming nights", "VIP cabanas popular", "Heated pools"]),
        }

    @keyword("Generate Water Park Slide")
    def generate_water_park_slide(self, park=None, slide_type=None, status=None):
        """Generates a water slide with height, speed, restrictions, safety, capacity and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``slide_type`` (default ``None``): Optional slide type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``slide_id``, ``slide_code``, ``name``, ``slide_type``, ``park_id``, ``park_name``, ``city``, ``zone``, ``height_m``, ``length_m``, ``flume_material``, ``flume_color``, ``open_or_enclosed``, ``raft_capacity``, ``tubes_available``, ``rafts_available``, ``min_height_cm``, ``max_weight_kg``, ``min_age``, ``max_speed_kmh``, ``avg_ride_seconds``, ``thrill_level``, ``water_pump_flow``, ``splash_pool_depth_m``, ``life_guard_required``, ``life_guard_present``, ``water_quality_pass``, ``last_safety_inspection``, ``next_safety_inspection``, ``throughput_per_hour``, ``queue_time_minutes``, ``fast_pass_available``, ``fast_pass_surcharge``, ``photo_ride``, ``photo_price``, ``operating_hours``, ``weather_closed``, ``maintenance_required``, ``maintenance_notes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Park Slide |
        """
        park = park or self.generate_water_park()
        slide_type = slide_type or random.choice(park.get("slide_types", self.SLIDE_TYPES))
        if slide_type not in self.SLIDE_TYPES:
            slide_type = "Tube Slide"
        min_height = random.choice([100, 110, 120, 130, 140])
        return {
            "slide_id": f"wtsl_{secrets.token_hex(4)}",
            "slide_code": f"SL-{random.randint(100, 999)}",
            "name": random.choice(self.SLIDE_NAMES),
            "slide_type": slide_type,
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "zone": random.choice(["Main Tower", "Kids Zone", "Adventure Zone", "Extreme Zone", "Family Zone", "Wave Pool Area"]),
            "height_m": round(random.uniform(4, 35), 1),
            "length_m": round(random.uniform(20, 220), 1),
            "flume_material": random.choice(["Fiberglass", "Composite", "Translucent fiberglass", "Steel", "Inflatable"]),
            "flume_color": random.choice(["Blue", "Red", "Yellow", "Green", "Orange", "Purple", "White", "Rainbow"]),
            "open_or_enclosed": random.choice(["Open", "Enclosed", "Partly enclosed", "Tube", "Funnel", "Half-pipe"]),
            "raft_capacity": random.choice([1, 1, 2, 2, 4, 5, 6]),
            "tubes_available": random.randint(10, 200),
            "rafts_available": random.randint(0, 80),
            "min_height_cm": min_height,
            "max_weight_kg": random.choice([100, 110, 120, 130, 140]),
            "min_age": random.choice([4, 6, 8, 10, 12]),
            "max_speed_kmh": random.choice([25, 30, 35, 40, 50, 60, 70]),
            "avg_ride_seconds": random.randint(15, 70),
            "thrill_level": random.choice(["Low", "Medium", "Medium", "High", "Extreme"]),
            "water_pump_flow": random.choice(["Low", "Medium", "High"]),
            "splash_pool_depth_m": round(random.uniform(0.2, 1.2), 1),
            "life_guard_required": True,
            "life_guard_present": random.choice([True, True, True, False]),
            "water_quality_pass": random.choice([True, True, True, False]),
            "last_safety_inspection": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "next_safety_inspection": (date.today() + timedelta(days=random.randint(1, 30))).isoformat(),
            "throughput_per_hour": random.randint(100, 1200),
            "queue_time_minutes": random.randint(5, 90),
            "fast_pass_available": random.choice([True, True, False]),
            "fast_pass_surcharge": round(random.uniform(25, 120), 2),
            "photo_ride": random.choice([False, False, True]),
            "photo_price": round(random.uniform(25, 75), 2) if random.choice([False, True]) else None,
            "operating_hours": random.choice(["10:00-18:00", "10:00-19:00", "11:00-20:00", "10:00-22:00"]),
            "weather_closed": random.choice([False, False, False, True]),
            "maintenance_required": random.choice([False, False, False, True]),
            "maintenance_notes": random.choice([None, None, None, "Pump filter cleaning", "Slide joint inspection", "Raft damage", "Low water pressure"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Most popular slide", "Great for families", "High thrill", "Best fast pass value", "Kids favorite", "New slide"]),
        }

    @keyword("Generate Water Park Visitor")
    def generate_water_park_visitor(self, name=None, visitor_type=None, city=None, status=None):
        """Generates a water park visitor with age, height, swimming ability, contacts, history and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``visitor_type`` (default ``None``): Optional visitor type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``visitor_type``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``height_cm``, ``weight_kg``, ``swimming_ability``, ``needs_life_jacket``, ``life_jacket_size``, ``health_restrictions``, ``is_pregnant``, ``has_skin_condition``, ``fear_of_water``, ``can_swim``, ``preferred_attractions``, ``favorite_slide_type``, ``prefers_shade``, ``owns_water_shoes``, ``owns_towel``, ``visits_count``, ``last_visit_date``, ``has_membership``, ``membership_tier``, ``loyalty_points``, ``birthday``, ``preferred_contact``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Water Park Visitor |
        """
        name = name or self._person()
        visitor_type = visitor_type or random.choice(self.VISITOR_TYPES)
        if visitor_type not in self.VISITOR_TYPES:
            visitor_type = "Adult"
        city = city or random.choice(self.CITIES)
        age = random.randint(2, 65) if visitor_type != "Toddler" else random.randint(1, 4)
        if visitor_type == "Child":
            age = random.randint(4, 12)
        return {
            "visitor_id": f"wtvs_{secrets.token_hex(4)}",
            "visitor_number": f"WV-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "visitor_type": visitor_type,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"visitor_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "height_cm": random.randint(80, 195),
            "weight_kg": random.randint(10, 130),
            "swimming_ability": random.choice(["Non-swimmer", "Beginner", "Beginner", "Intermediate", "Advanced", "Competitive"]),
            "needs_life_jacket": random.choice([False, True]),
            "life_jacket_size": random.choice(["Child S", "Child M", "Child L", "Adult S", "Adult M", "Adult L", "Adult XL"]),
            "health_restrictions": random.sample(self.HEALTH_RESTRICTIONS, k=random.randint(1, 2)),
            "is_pregnant": random.choice([False, False, False, True]),
            "has_skin_condition": random.choice([False, False, False, True]),
            "fear_of_water": random.choice([False, False, False, True]),
            "can_swim": random.choice([True, True, False]),
            "preferred_attractions": random.sample(self.ATTRACTION_TYPES, k=random.randint(1, 3)),
            "favorite_slide_type": random.choice(self.SLIDE_TYPES),
            "prefers_shade": random.choice([False, False, True]),
            "owns_water_shoes": random.choice([True, True, False]),
            "owns_towel": random.choice([True, True, False]),
            "visits_count": random.randint(0, 50),
            "last_visit_date": (date.today() - timedelta(days=random.randint(1, 180))).isoformat(),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "loyalty_points": random.randint(0, 3000),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Google", "School", "Hotel"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "Loves wave pool", "Kids birthday party", "Season pass holder", "First visit", "Needs life jacket", "Prefers cabana"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
        }

    @keyword("Generate Water Park Ticket Booking")
    def generate_water_park_ticket_booking(self, park=None, visitor=None, days_from_now=None, status=None):
        """Generates a water park ticket booking with tickets, pricing, rentals, payment and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``park_id``, ``park_name``, ``city``, ``visitor_id``, ``visitor_name``, ``visitor_phone``, ``visit_date``, ``arrival_time``, ``start_at``, ``ticket_type``, ``adults_count``, ``children_count``, ``toddlers_count``, ``total_guests``, ``adult_price``, ``child_price``, ``toddler_price``, ``ticket_total``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``waiver_signed``, ``height_restriction_acknowledged``, ``locker_number``, ``cabana_included``, ``cabana_number``, ``birthday_party``, ``birthday_guest_name``, ``checked_in``, ``checked_in_at``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Water Park Ticket Booking |
        """
        park = park or self.generate_water_park()
        visitor = visitor or self.generate_water_park_visitor(city=park.get("city"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([9, 10, 11, 12, 13, 14, 15, 16])
        tickets = random.randint(1, 8)
        adults = random.randint(1, max(1, tickets))
        children = max(0, tickets - adults)
        adults = tickets - children
        toddler = random.choice([0, 0, 1]) if children > 0 else 0
        adult_price = float(park.get("adult_ticket_price", 180))
        child_price = float(park.get("child_ticket_price", 110))
        toddler_price = float(park.get("toddler_ticket_price", 40))
        child_count = max(0, children - toddler)
        ticket_total = round(adults * adult_price + child_count * child_price + toddler * toddler_price, 2)
        extras = []
        for desc, cost in random.sample([("Locker rental", float(park.get("locker_price", 25))), ("Towel rental", float(park.get("towel_rental_price", 20))), ("Life jacket rental", float(park.get("life_jacket_price", 15))), ("Cabana upgrade", 350.0), ("Fast pass", 90.0), ("Lunch voucher", 65.0), ("Photo package", 75.0)], k=random.randint(0, 3)):
            extras.append({"description": desc, "price": cost})
        extras_total = round(sum(e["price"] for e in extras), 2)
        subtotal = round(ticket_total + extras_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"wtbk_{secrets.token_hex(5)}",
            "booking_reference": f"WT-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "visitor_phone": visitor.get("phone"),
            "visit_date": day.isoformat(),
            "arrival_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "ticket_type": random.choice(["Day Ticket", "Afternoon Ticket", "Family Package", "Group Ticket", "VIP Ticket", "Night Ticket"]),
            "adults_count": adults,
            "children_count": child_count,
            "toddlers_count": toddler,
            "total_guests": tickets,
            "adult_price": adult_price,
            "child_price": child_price,
            "toddler_price": toddler_price,
            "ticket_total": ticket_total,
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "SPLASH10", "FAMILY15", "ONLINE5"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid"]),
            "booking_channel": random.choice(["Website", "App", "Walk-in", "Hotel Desk", "Group Sales", "Phone"]),
            "waiver_signed": random.choice([True, True, True, False]),
            "height_restriction_acknowledged": random.choice([True, True, False]),
            "locker_number": f"L-{random.randint(1, 1000):04d}" if random.choice([False, True]) else None,
            "cabana_included": random.choice([False, False, True]),
            "cabana_number": f"C-{random.randint(1, 80):02d}" if random.choice([False, True]) else None,
            "birthday_party": random.choice([False, False, True]),
            "birthday_guest_name": self._person() if random.choice([False, True]) else None,
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(hours=random.randint(1, 6))) if day <= date.today() and random.choice([False, True]) else None,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day <= date.today() else None,
            "notes": random.choice(["", "Family day out", "Birthday party", "First visit", "Needs life jackets", "Locker requested", "VIP cabana"]),
            "status": status or random.choice(self.TICKET_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Water Park Cabana Booking")
    def generate_water_park_cabana_booking(self, park=None, visitor=None, cabana_type=None, days_from_now=None, status=None):
        """Generates a water park cabana booking with type, location, amenities, guests, pricing and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``cabana_type`` (default ``None``): Optional cabana type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``cabana_booking_id``, ``booking_reference``, ``park_id``, ``park_name``, ``city``, ``visitor_id``, ``visitor_name``, ``visitor_phone``, ``cabana_type``, ``cabana_number``, ``zone``, ``booking_date``, ``start_time``, ``end_time``, ``duration_hours``, ``capacity``, ``guests_count``, ``shaded``, ``amenities``, ``priority_food_service``, ``private_entrance``, ``base_price``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``birthday_celebration``, ``food_preorder``, ``checked_in``, ``satisfaction_rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Water Park Cabana Booking |
        """
        park = park or self.generate_water_park()
        visitor = visitor or self.generate_water_park_visitor(city=park.get("city"))
        cabana_type = cabana_type or random.choice(self.CABANA_TYPES)
        if cabana_type not in self.CABANA_TYPES:
            cabana_type = "Standard Cabana"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7]))
        capacity = random.randint(6, 20) if "Cabana" in cabana_type or "Gazebo" in cabana_type else random.randint(2, 6)
        guests = random.randint(1, capacity)
        price = round(random.uniform(150, 1200) * (1.5 if "VIP" in cabana_type else 1.0), 2)
        extras = []
        for desc, cost in random.sample([("Fruit platter", 95), ("Soft drink package", 120), ("Towel set", 80), ("Private waiter", 200), ("Cooler with ice", 50), ("Snack basket", 150)], k=random.randint(0, 3)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        subtotal = round(price + extras_total, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        return {
            "cabana_booking_id": f"wtcb_{secrets.token_hex(5)}",
            "booking_reference": f"WTC-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "visitor_phone": visitor.get("phone"),
            "cabana_type": cabana_type,
            "cabana_number": f"C-{random.randint(1, 80):02d}",
            "zone": random.choice(["Wave Pool Deck", "Lazy River", "Family Zone", "VIP Terrace", "Kids Area", "Quiet Zone"]),
            "booking_date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "11:00", "12:00"]),
            "end_time": random.choice(["16:00", "17:00", "18:00", "19:00"]),
            "duration_hours": random.choice([6, 7, 8, 9]),
            "capacity": capacity,
            "guests_count": guests,
            "shaded": True,
            "amenities": random.sample(["Sun loungers", "Table and chairs", "Ceiling fan", "Mini fridge", "Private shower", "TV", "Safe", "Power outlets", "Mist cooling", "Towels", "Bottle service", "Wi-Fi"], k=random.randint(4, 8)),
            "priority_food_service": "VIP" in cabana_type or random.choice([False, True]),
            "private_entrance": "VIP" in cabana_type or random.choice([False, True]),
            "base_price": price,
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "discount": round(subtotal * random.choice([0.0, 0.0, 0.05]), 2),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Website", "App", "Phone", "Walk-in", "Hotel Concierge"]),
            "birthday_celebration": random.choice([False, False, True]),
            "food_preorder": random.choice([False, False, True]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day <= date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["pending", "confirmed", "confirmed", "confirmed", "completed", "cancelled", "no_show"])),
            "notes": random.choice(["", "VIP celebration", "Family group", "Shade requested", "Birthday setup", "Prefers quiet zone", "Food preorder"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Water Park Locker Rental")
    def generate_water_park_locker_rental(self, park=None, visitor=None, status=None):
        """Generates a water park locker rental with locker size, key, deposit, fee, return and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``park_id``, ``park_name``, ``city``, ``visitor_id``, ``visitor_name``, ``phone``, ``locker_number``, ``locker_size``, ``locker_location``, ``lock_method``, ``access_code``, ``wristband_number``, ``rented_at``, ``returned_at``, ``returned``, ``fee``, ``deposit``, ``deposit_paid``, ``deposit_refunded``, ``key_returned``, ``key_replacement_fee``, ``overstay_fee``, ``payment_method``, ``payment_status``, ``currency``, ``staff_name``, ``sanitized``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Park Locker Rental |
        """
        park = park or self.generate_water_park()
        visitor = visitor or self.generate_water_park_visitor(city=park.get("city"))
        rented = self._now() - timedelta(minutes=random.randint(30, 360))
        returned = random.choice([False, False, False, True])
        locker_size = random.choice(["Small", "Medium", "Large", "Family Locker", "VIP Locker"])
        fee = round(float(park.get("locker_price", 25)) * (1.5 if "Family" in locker_size or "VIP" in locker_size else 1.0), 2)
        deposit = round(random.uniform(0, 100), 2)
        return {
            "rental_id": f"wtlr_{secrets.token_hex(5)}",
            "rental_number": f"WTL-{rented.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "phone": visitor.get("phone"),
            "locker_number": f"L-{random.randint(1, 1000):04d}",
            "locker_size": locker_size,
            "locker_location": random.choice(["Main Changing Room", "Family Changing Room", "VIP Area", "Pool Entrance", "Kids Area", "Outdoor Lockers"]),
            "lock_method": random.choice(["Digital PIN", "Wristband Key", "Physical Key", "App Lock"]),
            "access_code": f"{random.randint(1000, 9999)}",
            "wristband_number": f"WB-{random.randint(10000, 99999)}",
            "rented_at": self._iso(rented),
            "returned_at": self._iso(rented + timedelta(minutes=random.randint(60, 300))) if returned else None,
            "returned": returned,
            "fee": fee,
            "deposit": deposit,
            "deposit_paid": deposit if random.choice([True, True, False]) else 0.0,
            "deposit_refunded": deposit if returned and random.choice([True, True, False]) else 0.0,
            "key_returned": returned and random.choice([True, True, False]),
            "key_replacement_fee": round(random.uniform(50, 150), 2) if not returned and random.choice([False, True]) else 0.0,
            "overstay_fee": round(random.uniform(0, 30), 2) if not returned and random.choice([False, True]) else 0.0,
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Wristband"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "currency": "SAR",
            "staff_name": self._person(),
            "sanitized": random.choice([True, True, False]),
            "status": status or ("returned" if returned else random.choice(["rented", "rented", "rented", "overdue", "lost_key", "damaged"])),
            "notes": random.choice(["", "Family locker requested", "VIP area", "Wristband key", "Returned on time", "Children's items inside"]),
        }

    @keyword("Generate Water Park Membership")
    def generate_water_park_membership(self, park=None, visitor=None, tier=None, status=None):
        """Generates a water park membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``park_id``, ``park_name``, ``city``, ``visitor_id``, ``visitor_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``free_visits_included``, ``free_visits_used``, ``discount_percent``, ``free_locker``, ``free_towel``, ``free_life_jacket``, ``priority_entry``, ``cabana_discount_percent``, ``food_discount_percent``, ``guest_passes``, ``family_members_count``, ``free_parking``, ``birthday_perk``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Family``, ``Student``, ``Summer Pass``, ``Annual Pass``.

        Example:
        | ${result}= | Generate Water Park Membership |
        """
        park = park or self.generate_water_park()
        visitor = visitor or self.generate_water_park_visitor(city=park.get("city"))
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 599, "Silver": 999, "Gold": 1699, "VIP": 2999, "Family": 2499, "Student": 399, "Summer Pass": 799, "Annual Pass": 1999}
        price = round(float(price_map.get(tier, 999)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"wtms_{secrets.token_hex(5)}",
            "membership_number": f"WTM-{random.randint(100000, 999999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "phone": visitor.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Seasonal", "Monthly", "Annual", "One-time"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "free_visits_included": {"Basic": 2, "Silver": 4, "Gold": 999, "VIP": 999, "Family": 999, "Student": 4, "Summer Pass": 999, "Annual Pass": 999}.get(tier, 4),
            "free_visits_used": random.randint(0, 6),
            "discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 20, "Family": 15, "Student": 10, "Summer Pass": 10, "Annual Pass": 15}.get(tier, 10),
            "free_locker": tier in ("Gold", "VIP", "Family", "Annual Pass") or random.choice([False, True]),
            "free_towel": random.choice([True, True, False]),
            "free_life_jacket": random.choice([False, True]),
            "priority_entry": tier in ("Gold", "VIP", "Annual Pass"),
            "cabana_discount_percent": random.choice([0, 10, 15, 20]),
            "food_discount_percent": random.choice([0, 5, 10, 15]),
            "guest_passes": random.randint(0, 4),
            "family_members_count": random.randint(2, 5) if tier == "Family" else 1,
            "free_parking": tier in ("VIP", "Annual Pass") or random.choice([False, False, True]),
            "birthday_perk": random.choice([True, True, False]),
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 2000), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Family membership", "Loves wave pool", "VIP member", "Summer pass holder", "Annual pass", "Birthday parties regular"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Water Park Party Booking")
    def generate_water_park_party_booking(self, park=None, host_name=None, days_from_now=None, status=None):
        """Generates a water park party booking with theme, guests, package, catering, timing, pricing and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``host_name`` (default ``None``): Optional host name override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``party_id``, ``party_number``, ``park_id``, ``park_name``, ``city``, ``host_name``, ``host_phone``, ``host_email``, ``birthday_person_name``, ``birthday_age``, ``party_date``, ``start_time``, ``start_at``, ``end_time``, ``duration_hours``, ``package_name``, ``theme``, ``guests_included``, ``guests_confirmed``, ``adults_attending``, ``cabana_reserved``, ``cabana_number``, ``zone``, ``food_menu``, ``cake_provided_by``, ``private_area``, ``dedicated_host``, ``host_name_assigned``, ``lifeguard_for_group``, ``towel_rental_included``, ``waivers_received``, ``price_per_guest``, ``package_price``, ``extras``, ``extras_total``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``checked_in``, ``satisfaction_rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Water Park Party Booking |
        """
        park = park or self.generate_water_park()
        host_name = host_name or self._person()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 21, 30]))
        hour = random.choice([10, 11, 12, 13, 14, 15, 16])
        guests = random.randint(8, 40)
        package = random.choice(["Bronze Splash", "Silver Splash", "Gold Splash", "VIP Splash", "Family Party"])
        per_guest = {"Bronze Splash": 90, "Silver Splash": 120, "Gold Splash": 155, "VIP Splash": 210, "Family Party": 110}.get(package, 120)
        package_price = round(per_guest * guests, 2)
        extras = []
        for desc, cost in random.sample([("Party cabana", 450), ("Cake", 350), ("Balloon decorations", 250), ("Photographer", 600), ("Goodie bags", 300), ("Pizza platters", 500), ("Private lifeguard", 400), ("Towel rental", 80)], k=random.randint(0, 3)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        subtotal = round(package_price + extras_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * random.choice([0.25, 0.5, 1.0]), 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "party_id": f"wtpy_{secrets.token_hex(5)}",
            "party_number": f"WTP-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "host_name": host_name,
            "host_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "host_email": f"party_{secrets.token_hex(3)}@example.sa",
            "birthday_person_name": self._person(),
            "birthday_age": random.randint(4, 16),
            "party_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_time": (start + timedelta(hours=random.choice([3, 4, 5]))).strftime("%H:%M"),
            "duration_hours": random.choice([3, 4, 5]),
            "package_name": package,
            "theme": random.choice(["Tropical", "Mermaid", "Pirate", "Pool Party", "Neon Splash", "Jungle", "Candy", "Superhero"]),
            "guests_included": guests,
            "guests_confirmed": random.randint(0, guests),
            "adults_attending": random.randint(2, 15),
            "cabana_reserved": random.choice([True, True, False]),
            "cabana_number": f"C-{random.randint(1, 80):02d}" if random.choice([False, True]) else None,
            "zone": random.choice(["Kids Splash Pad", "Wave Pool", "Family Zone", "Party Cabana", "Lazy River"]),
            "food_menu": random.sample(["Pizza", "Sliders", "Chicken tenders", "Fries", "Fruit skewers", "Ice cream", "Cake", "Juice boxes", "Soft drinks"], k=random.randint(3, 6)),
            "cake_provided_by": random.choice(["Park", "Family", "Not decided"]),
            "private_area": random.choice([False, False, True]),
            "dedicated_host": random.choice([True, True, False]),
            "host_name_assigned": self._person(),
            "lifeguard_for_group": random.choice([False, True]),
            "towel_rental_included": random.choice([False, True]),
            "waivers_received": random.choice([True, True, False]),
            "price_per_guest": per_guest,
            "package_price": package_price,
            "extras": extras,
            "extras_total": extras_total,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "payment_status": "paid" if deposit >= total else ("partial" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["pending", "confirmed", "confirmed", "deposit_paid", "completed", "cancelled"])),
            "notes": random.choice(["", "Birthday celebration", "Parents bringing cake", "VIP package", "School group", "Allergy info received", "Private area requested"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
        }
