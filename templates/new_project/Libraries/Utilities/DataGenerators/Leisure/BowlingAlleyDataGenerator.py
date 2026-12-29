import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BowlingAlleyDataGenerator:
    """
    Robot Framework library for bowling-alley test data: alleys, lanes, bowlers,
    reservations, games, leagues, shoe rentals and pro shop sales.

    Examples:
    | ${alley}= | Generate Bowling Alley | city=Riyadh |
    | ${lane}= | Generate Bowling Lane | alley=${alley} |
    | ${reservation}= | Generate Bowling Reservation | alley=${alley} | lane=${lane} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    LANE_TYPES = ["Standard Lane", "Cosmic Bowling Lane", "VIP Lane", "Duckpin Lane", "Candlepin Lane", "Five-Pin Lane", "Private Party Lane", "League Lane", "Bumper Lane", "Kids Lane"]
    GAME_TYPES = ["Open Play", "League Game", "Tournament Game", "Birthday Party", "Corporate Event", "Cosmic Bowl", "Family Fun", "Practice Session", "Training Session", "Glow Bowl"]
    BALL_WEIGHTS = ["6 lb", "7 lb", "8 lb", "9 lb", "10 lb", "11 lb", "12 lb", "13 lb", "14 lb", "15 lb", "16 lb"]
    BALL_TYPES = ["Plastic", "Urethane", "Reactive Resin", "Hybrid", "Particle", "Spare Ball", "House Ball"]
    BALL_BRANDS = ["Brunswick", "Storm", "Hammer", "Motiv", "Roto Grip", "Ebonite", "Columbia 300", "Track", "AMF"]
    SHOE_SIZES = ["35", "36", "37", "38", "39", "40", "41", "42", "43", "44", "45", "46", "47", "48"]
    LEAGUE_FORMATS = ["Team League", "Doubles League", "Singles League", "Mixed League", "Youth League", "Senior League", "Corporate League", "Scratch League", "Handicap League"]
    RESERVATION_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "active", "completed", "completed", "cancelled", "no_show"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    ALLEY_NAMES = ["Strike Zone Bowling", "Pin Palace", "Royal Lanes", "City Lanes Bowling", "Lucky Strike", "All Star Bowling", "Bowling Oasis", "King Pin Lanes"]
    PRODUCTS = ["Bowling Ball", "Bowling Shoes", "Wrist Support", "Bowling Glove", "Rosin Bag", "Ball Cleaner", "Towel", "Ball Bag", "Shoe Covers", "Scorebook", "Thumb Tape", "Socks"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BowlingAlleyDataGenerator.FIRST_NAMES)} {random.choice(BowlingAlleyDataGenerator.LAST_NAMES)}"

    @keyword("Get Bowling Alley Lane Types")
    def get_bowling_alley_lane_types(self):
        """Returns supported bowling lane types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bowling Alley Lane Types |
        """
        return list(self.LANE_TYPES)

    @keyword("Get Bowling Ball Weights")
    def get_bowling_ball_weights(self):
        """Returns supported bowling ball weight labels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bowling Ball Weights |
        """
        return list(self.BALL_WEIGHTS)

    @keyword("Generate Bowling Alley")
    def generate_bowling_alley(self, name=None, city=None, status=None):
        """Generates a bowling alley with lanes, pricing, amenities, leagues and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``alley_id``, ``alley_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``opened_year``, ``floor_area_sqm``, ``lanes_count``, ``lane_types``, ``cosmic_lanes``, ``vip_lanes``, ``bumper_lanes``, ``ball_returns``, ``house_balls_count``, ``ball_weights_available``, ``shoe_sizes_available``, ``shoe_pairs_count``, ``free_style_available``, ``bumpers_available``, ``ramps_available``, ``cosmic_bowling``, ``glow_bowling``, ``party_rooms``, ``party_packages``, ``restaurant``, ``snack_bar``, ``cafe``, ``arcade``, ``pro_shop``, ``bar``, ``wifi``, ``league_nights``, ``leagues_count``, ``open_play_price_per_game``, ``shoe_rental_price``, ``hourly_lane_price``, ``cosmic_price_per_game``, ``vip_lane_price_per_hour``, ``party_package_price``, ``average_spend_per_visit``, ``currency``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``wheelchair_accessible``, ``parking_spaces``, ``staff_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bowling Alley |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.ALLEY_NAMES)} {city}"
        lanes = random.randint(6, 48)
        return {
            "alley_id": f"baly_{secrets.token_hex(4)}",
            "alley_code": f"BW-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@bowling.example.sa",
            "website": f"https://www.bowling_{secrets.token_hex(2)}.example.sa",
            "opened_year": random.randint(2005, 2024),
            "floor_area_sqm": round(random.uniform(800, 5000), 1),
            "lanes_count": lanes,
            "lane_types": random.sample(self.LANE_TYPES, k=random.randint(3, 6)),
            "cosmic_lanes": random.randint(0, lanes),
            "vip_lanes": random.randint(0, 4),
            "bumper_lanes": random.randint(0, lanes // 2),
            "ball_returns": lanes,
            "house_balls_count": lanes * random.randint(4, 8),
            "ball_weights_available": random.sample(self.BALL_WEIGHTS, k=random.randint(5, 9)),
            "shoe_sizes_available": random.sample(self.SHOE_SIZES, k=random.randint(8, 14)),
            "shoe_pairs_count": random.randint(40, 400),
            "free_style_available": random.choice([True, True, True, False]),
            "bumpers_available": random.choice([True, True, False]),
            "ramps_available": random.choice([True, True, False]),
            "cosmic_bowling": random.choice([True, True, False]),
            "glow_bowling": random.choice([True, False]),
            "party_rooms": random.randint(0, 6),
            "party_packages": random.choice([True, True, False]),
            "restaurant": random.choice([True, True, False]),
            "snack_bar": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "arcade": random.choice([True, True, False]),
            "pro_shop": random.choice([True, True, False]),
            "bar": random.choice([False, False, True]),
            "wifi": random.choice([True, True, False]),
            "league_nights": random.sample(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], k=random.randint(1, 4)),
            "leagues_count": random.randint(0, 20),
            "open_play_price_per_game": round(random.uniform(15, 45), 2),
            "shoe_rental_price": round(random.uniform(5, 20), 2),
            "hourly_lane_price": round(random.uniform(80, 250), 2),
            "cosmic_price_per_game": round(random.uniform(25, 60), 2),
            "vip_lane_price_per_hour": round(random.uniform(200, 600), 2),
            "party_package_price": round(random.uniform(500, 3500), 2),
            "average_spend_per_visit": round(random.uniform(60, 220), 2),
            "currency": "SAR",
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "parking_spaces": random.randint(10, 250),
            "staff_count": random.randint(8, 90),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 3000),
            "opening_hours": random.choice(["10:00-01:00", "12:00-02:00", "10:00-23:00", "14:00-02:00", "10:00-00:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Family friendly", "Great cosmic bowling", "League house", "Birthday party specialist", "Pro shop on site", "New lanes installed"]),
        }

    @keyword("Generate Bowling Lane")
    def generate_bowling_lane(self, alley=None, lane_type=None, status=None):
        """Generates a bowling lane with oil pattern, pins, scoring, dimensions, conditions and status.

        Arguments:
        - ``alley`` (default ``None``): Optional alley value; the default or a generated value is used when omitted.
        - ``lane_type`` (default ``None``): Optional lane type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lane_id``, ``lane_code``, ``lane_number``, ``lane_type``, ``alley_id``, ``alley_name``, ``city``, ``pair_number``, ``length_ft``, ``width_in``, ``surface``, ``surface_brand``, ``oil_pattern``, ``oil_length_ft``, ``oil_volume``, ``lane_condition``, ``gutter_type``, ``bumpers_available``, ``bumpers_active``, ``cosmic_mode_capable``, ``scoring_system``, ``projector_working``, ``foul_line_sensor``, ``pin_deck_status``, ``pinsetter``, ``pinsetter_cycle_count``, ``ball_return_working``, ``lighting_mode``, ``sound_zone``, ``accessible_seating``, ``seats_count``, ``table_number``, ``hourly_rate``, ``per_game_rate``, ``open_bowling_available``, ``league_assigned``, ``league_name``, ``reserved_now``, ``last_maintenance_date``, ``next_maintenance_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bowling Lane |
        """
        alley = alley or self.generate_bowling_alley()
        lane_type = lane_type or random.choice(alley.get("lane_types", self.LANE_TYPES))
        if lane_type not in self.LANE_TYPES:
            lane_type = "Standard Lane"
        lane_number = random.randint(1, int(alley.get("lanes_count", 24) or 24))
        return {
            "lane_id": f"blan_{secrets.token_hex(4)}",
            "lane_code": f"LN-{lane_number:02d}",
            "lane_number": lane_number,
            "lane_type": lane_type,
            "alley_id": alley.get("alley_id"),
            "alley_name": alley.get("name"),
            "city": alley.get("city"),
            "pair_number": (lane_number + 1) // 2,
            "length_ft": round(random.uniform(60, 62.83), 2),
            "width_in": 41.5,
            "surface": random.choice(["Synthetic", "Wood", "Hybrid"]),
            "surface_brand": random.choice(["Brunswick Anvilane", "AMF HPL", "Synthetic Pro", "Wood Classic"]),
            "oil_pattern": random.choice(["House Shot", "Sport Pattern", "Challenge Pattern", "Oil Short", "Oil Long", "Dry Lane", "Heavy Oil"]),
            "oil_length_ft": random.randint(32, 45),
            "oil_volume": random.choice(["light", "medium", "medium", "heavy"]),
            "lane_condition": random.choice(["excellent", "good", "good", "fair", "maintenance"]),
            "gutter_type": random.choice(["Standard", "Bumper", "Capped"]),
            "bumpers_available": "Bumper" in lane_type or random.choice([True, True, False]),
            "bumpers_active": random.choice([False, False, False, True]),
            "cosmic_mode_capable": "Cosmic" in lane_type or random.choice([False, True]),
            "scoring_system": random.choice(["Brunswick Vector", "AMF Conqueror", "QubicaAMF", "Kegel Scoring", "Legacy Scoring"]),
            "projector_working": random.choice([True, True, True, False]),
            "foul_line_sensor": random.choice([True, True, False]),
            "pin_deck_status": random.choice(["good", "good", "good", "needs cleaning", "maintenance"]),
            "pinsetter": random.choice(["Brunswick GS-X", "AMF XLi", "String Pinsetter", "Free-Fall Pinsetter"]),
            "pinsetter_cycle_count": random.randint(1000, 900000),
            "ball_return_working": random.choice([True, True, True, False]),
            "lighting_mode": random.choice(["Standard", "Cosmic", "Glow", "Party", "Dim"]),
            "sound_zone": random.choice(["Zona A", "Zona B", "Zona C"]),
            "accessible_seating": random.choice([True, True, False]),
            "seats_count": random.randint(6, 12),
            "table_number": random.randint(1, 24),
            "hourly_rate": round(random.uniform(80, 260), 2),
            "per_game_rate": round(random.uniform(15, 50), 2),
            "open_bowling_available": random.choice([True, True, False]),
            "league_assigned": random.choice([True, True, False]),
            "league_name": random.choice([None, "Monday Mixed League", "Riyadh Rollers", "Friday Night League", "Kids Bowling Club"]) if random.choice([False, True]) else None,
            "reserved_now": random.choice([False, False, False, True]),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 60))).isoformat(),
            "next_maintenance_date": (date.today() + timedelta(days=random.randint(1, 30))).isoformat(),
            "status": status or random.choice(["available", "available", "available", "reserved", "active", "cleaning", "maintenance", "out_of_service"]),
            "notes": random.choice(["", "Great oil pattern", "Near snack bar", "Cosmic-ready", "Family favorite", "New pins", "Slight ball return noise"]),
        }

    @keyword("Generate Bowler")
    def generate_bowler(self, name=None, city=None, status=None):
        """Generates a bowler profile with average, style, ball preferences, league history and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``bowler_id``, ``bowler_number``, ``name``, ``gender``, ``age``, ``phone``, ``email``, ``city``, ``district``, ``preferred_alley``, ``preferred_lane_number``, ``handedness``, ``bowling_style``, ``approach``, ``average_score``, ``highest_game``, ``highest_series``, ``games_bowled``, ``strikes_per_game``, ``spares_per_game``, ``open_frames_per_game``, ``preferred_ball_weight``, ``preferred_ball_type``, ``favorite_brand``, ``owns_ball``, ``owns_shoes``, ``shoe_size``, ``uses_bumpers``, ``needs_ramp``, ``league_member``, ``league_name``, ``team_name``, ``is_youth``, ``is_senior``, ``membership_tier``, ``loyalty_points``, ``visits_per_month``, ``last_visit_date``, ``preferred_time``, ``preferred_contact``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Bowler |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        average = random.randint(90, 235)
        return {
            "bowler_id": f"bwlr_{secrets.token_hex(4)}",
            "bowler_number": f"BL-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(6, 80),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"bowler_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "preferred_alley": random.choice(self.ALLEY_NAMES),
            "preferred_lane_number": random.randint(1, 40),
            "handedness": random.choice(["Right-handed", "Right-handed", "Right-handed", "Left-handed"]),
            "bowling_style": random.choice(["Two-handed", "One-handed", "Backup", "Stroker", "Tweener", "Cranker", "Traditional", "No-thumb"]),
            "approach": random.choice(["Power", "Balanced", "Control", "Speed-dominant", "Revolutions"]),
            "average_score": average,
            "highest_game": min(300, average + random.randint(20, 90)),
            "highest_series": min(900, average * 3 + random.randint(30, 180)),
            "games_bowled": random.randint(5, 4000),
            "strikes_per_game": round(random.uniform(2, 8), 1),
            "spares_per_game": round(random.uniform(1, 5), 1),
            "open_frames_per_game": round(random.uniform(0.5, 4), 1),
            "preferred_ball_weight": random.choice(self.BALL_WEIGHTS),
            "preferred_ball_type": random.choice(self.BALL_TYPES),
            "favorite_brand": random.choice(self.BALL_BRANDS),
            "owns_ball": random.choice([True, True, False]),
            "owns_shoes": random.choice([True, True, False]),
            "shoe_size": random.choice(self.SHOE_SIZES),
            "uses_bumpers": random.choice([False, False, True]),
            "needs_ramp": random.choice([False, False, False, True]),
            "league_member": random.choice([True, True, False]),
            "league_name": random.choice([None, "Monday Mixed League", "Riyadh Rollers", "Friday Night League"]) if random.choice([False, True]) else None,
            "team_name": random.choice([None, "Strike Force", "Pin Crushers", "Lucky Strikes", "Split Happens"]) if random.choice([False, True]) else None,
            "is_youth": random.choice([False, False, False, True]),
            "is_senior": False,
            "membership_tier": random.choice(["Guest", "Basic", "Silver", "Gold", "VIP"]),
            "loyalty_points": random.randint(0, 5000),
            "visits_per_month": random.randint(0, 12),
            "last_visit_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Late Night", "Weekend"]),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "referral_source": random.choice(["Walk-in", "Friend", "Google", "Instagram", "League", "School"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "League regular", "Loves cosmic bowling", "Two-handed bowler", "Left-handed", "Brings family", "Kids party regular"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 1000))),
        }

    @keyword("Generate Bowling Reservation")
    def generate_bowling_reservation(self, alley=None, lane=None, bowler=None, days_from_now=None, status=None):
        """Generates a bowling reservation with lane, time, guests, shoes, package, pricing and status.

        Arguments:
        - ``alley`` (default ``None``): Optional alley value; the default or a generated value is used when omitted.
        - ``lane`` (default ``None``): Optional lane value; the default or a generated value is used when omitted.
        - ``bowler`` (default ``None``): Optional bowler value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``reservation_id``, ``reservation_number``, ``alley_id``, ``alley_name``, ``city``, ``lane_id``, ``lane_number``, ``bowler_id``, ``customer_name``, ``customer_phone``, ``customer_email``, ``reservation_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_hours``, ``guests_count``, ``adults_count``, ``children_count``, ``lane_type``, ``lane_count``, ``bumpers_requested``, ``cosmic_requested``, ``party_room``, ``package_name``, ``food_preorder``, ``food_preorder_items``, ``shoes_rented``, ``shoe_sizes``, ``lane_fee``, ``shoe_fee``, ``package_fee``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``birthday_guest``, ``cake_arranged``, ``decorations_requested``, ``checked_in``, ``checked_in_at``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Bowling Reservation |
        """
        alley = alley or self.generate_bowling_alley()
        lane = lane or self.generate_bowling_lane(alley)
        bowler = bowler or self.generate_bowler(city=alley.get("city"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(10, 23)
        guests = random.randint(2, 12)
        hours = random.choice([1, 1.5, 2, 2.5, 3, 4])
        lane_rate = float(lane.get("hourly_rate", 120))
        shoe_price = float(alley.get("shoe_rental_price", 10))
        lane_total = round(lane_rate * hours, 2)
        shoe_total = round(shoe_price * guests, 2)
        package = random.choice([None, None, "Birthday Package", "Cosmic Bowl Package", "Family Package", "Corporate Package", "Party Package"])
        package_price = round(random.uniform(300, 2000), 2) if package else 0.0
        subtotal = round(lane_total + shoe_total + package_price, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        return {
            "reservation_id": f"bres_{secrets.token_hex(5)}",
            "reservation_number": f"BR-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "alley_id": alley.get("alley_id"),
            "alley_name": alley.get("name"),
            "city": alley.get("city"),
            "lane_id": lane.get("lane_id"),
            "lane_number": lane.get("lane_number"),
            "bowler_id": bowler.get("bowler_id"),
            "customer_name": bowler.get("name"),
            "customer_phone": bowler.get("phone"),
            "customer_email": bowler.get("email"),
            "reservation_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(hours=hours)),
            "duration_hours": hours,
            "guests_count": guests,
            "adults_count": max(0, guests - random.randint(0, 3)),
            "children_count": random.randint(0, 3),
            "lane_type": lane.get("lane_type"),
            "lane_count": 1,
            "bumpers_requested": random.choice([False, False, True]),
            "cosmic_requested": lane.get("cosmic_mode_capable", False) and random.choice([False, True]),
            "party_room": "Party" in (package or "") or "Birthday" in (package or ""),
            "package_name": package,
            "food_preorder": random.choice([False, True]),
            "food_preorder_items": random.sample(["Pizza", "Chicken tenders", "Fries", "Soft drinks", "Nachos", "Chicken wings", "Ice cream"], k=random.randint(0, 3)) if random.choice([False, True]) else [],
            "shoes_rented": random.randint(0, guests),
            "shoe_sizes": random.sample(self.SHOE_SIZES, k=random.randint(1, min(3, max(1, guests)))),
            "lane_fee": lane_total,
            "shoe_fee": shoe_total,
            "package_fee": package_price,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "STRIKE10", "COSMIC15", "FAMILY20"]),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Phone", "Website", "Walk-in", "App", "WhatsApp", "Instagram"]),
            "birthday_guest": "Birthday" in (package or ""),
            "cake_arranged": random.choice([False, False, True]),
            "decorations_requested": random.choice([False, False, True]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 60))) if day <= date.today() and random.choice([False, True]) else None,
            "status": status or random.choice(self.RESERVATION_STATUSES),
            "notes": random.choice(["", "Family with kids", "Birthday party", "Requested bumpers", "Corporate group", "Shoe size list provided", "Food pre-order"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Bowling Game")
    def generate_bowling_game(self, bowler=None, lane=None, reservation=None, status=None):
        """Generates a completed bowling game with frames, strikes, spares, score, rating and context.

        Arguments:
        - ``bowler`` (default ``None``): Optional bowler value; the default or a generated value is used when omitted.
        - ``lane`` (default ``None``): Optional lane value; the default or a generated value is used when omitted.
        - ``reservation`` (default ``None``): Optional reservation value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``game_id``, ``game_number``, ``alley_id``, ``alley_name``, ``city``, ``lane_id``, ``lane_number``, ``lane_type``, ``reservation_id``, ``reservation_number``, ``bowler_id``, ``bowler_name``, ``game_type``, ``game_date``, ``start_time``, ``duration_minutes``, ``frames_played``, ``strikes``, ``spares``, ``open_frames``, ``score``, ``handicap_pins``, ``ball_used``, ``ball_weight``, ``ball_brand``, ``shoes_rented``, ``shoe_size``, ``bumpers_used``, ``cosmic_mode``, ``opponents_count``, ``game_result``, ``personal_best``, ``series_best``, ``player_rating``, ``food_items``, ``food_total``, ``currency``, ``scorekeeper_name``, ``scoring_issue``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Bowling Game |
        """
        reservation = reservation or self.generate_bowling_reservation()
        lane = lane or {"lane_id": reservation.get("lane_id"), "lane_code": f"LN-{int(reservation.get('lane_number', 1) or 1):02d}", "lane_number": reservation.get("lane_number"), "lane_type": reservation.get("lane_type"), "alley_name": reservation.get("alley_name"), "city": reservation.get("city")}
        bowler = bowler or self.generate_bowler(name=reservation.get("customer_name"), city=reservation.get("city"))
        strikes = random.randint(0, 10)
        spares = random.randint(0, min(10, max(0, 10 - strikes)))
        score = min(300, random.randint(70, 230) + strikes * 4)
        start = self._now() - timedelta(days=random.randint(0, 30), minutes=random.randint(0, 600))
        ball = random.choice(self.PRODUCTS)
        return {
            "game_id": f"bgam_{secrets.token_hex(5)}",
            "game_number": f"G-{random.randint(100000, 999999)}",
            "alley_id": reservation.get("alley_id"),
            "alley_name": reservation.get("alley_name"),
            "city": reservation.get("city"),
            "lane_id": lane.get("lane_id"),
            "lane_number": lane.get("lane_number"),
            "lane_type": lane.get("lane_type"),
            "reservation_id": reservation.get("reservation_id"),
            "reservation_number": reservation.get("reservation_number"),
            "bowler_id": bowler.get("bowler_id"),
            "bowler_name": bowler.get("name") or reservation.get("customer_name"),
            "game_type": random.choice(self.GAME_TYPES),
            "game_date": start.date().isoformat(),
            "start_time": start.strftime("%H:%M"),
            "duration_minutes": random.choice([25, 35, 45, 55, 70, 90]),
            "frames_played": 10,
            "strikes": strikes,
            "spares": spares,
            "open_frames": max(0, 10 - strikes - spares),
            "score": score,
            "handicap_pins": random.choice([0, 0, 0, 10, 20, 30]),
            "ball_used": random.choice(self.BALL_TYPES),
            "ball_weight": random.choice(self.BALL_WEIGHTS),
            "ball_brand": random.choice(self.BALL_BRANDS),
            "shoes_rented": random.choice([True, False]),
            "shoe_size": bowler.get("shoe_size", random.choice(self.SHOE_SIZES)),
            "bumpers_used": bool(lane.get("bumpers_active", False)) or random.choice([False, False, True]),
            "cosmic_mode": bool(lane.get("cosmic_mode_capable", False)) and random.choice([False, True]),
            "opponents_count": random.randint(0, 5),
            "game_result": random.choice(["win", "win", "loss", "loss", "tie", "practice"]),
            "personal_best": score >= int(bowler.get("highest_game", 200) or 200),
            "series_best": random.choice([False, False, True]),
            "player_rating": random.choice([None, None, 4, 5, 5]),
            "food_items": random.sample(["Soft drink", "Popcorn", "Pizza", "Nachos", "Fries", "Chicken wings", "None"], k=random.randint(1, 2)),
            "food_total": round(random.uniform(0, 95), 2) if random.choice([False, True]) else 0.0,
            "currency": "SAR",
            "scorekeeper_name": self._person(),
            "scoring_issue": random.choice([None, None, None, "Score correction requested", "Lane sensor glitch", "Pin reset delay"]),
            "notes": random.choice(["", "Great game", "First strike!", "Kids used bumpers", "Cosmic mode", "League practice", "Fun family game"]),
            "status": status or random.choice(["completed", "completed", "completed", "completed", "voided", "in_progress"]),
        }

    @keyword("Generate Bowling League")
    def generate_bowling_league(self, alley=None, league_format=None, status=None):
        """Generates a bowling league with teams, schedule, format, fees, standings and status.

        Arguments:
        - ``alley`` (default ``None``): Optional alley value; the default or a generated value is used when omitted.
        - ``league_format`` (default ``None``): Optional league format value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``league_id``, ``league_code``, ``name``, ``alley_id``, ``alley_name``, ``city``, ``league_format``, ``handicap_system``, ``base_average``, ``teams_count``, ``players_per_team``, ``players_total``, ``weeks_total``, ``weeks_completed``, ``games_per_night``, ``league_night``, ``start_time``, ``season_start_date``, ``season_end_date``, ``team_fee``, ``per_player_fee``, ``currency``, ``prize_pool``, ``first_place_prize``, ``trophies``, ``awards_night``, ``sanctioned``, ``youth_league``, ``senior_league``, ``mixed_gender``, ``registration_open``, ``rainout_policy``, ``standings``, ``rules``, ``organizer_name``, ``contact_phone``, ``status``, ``notes``, ``rank``, ``team_name``, ``points``.

        Example:
        | ${result}= | Generate Bowling League |
        """
        alley = alley or self.generate_bowling_alley()
        league_format = league_format or random.choice(self.LEAGUE_FORMATS)
        if league_format not in self.LEAGUE_FORMATS:
            league_format = "Team League"
        teams = random.randint(4, 20)
        weeks = random.randint(6, 30)
        fee = round(random.uniform(200, 900), 2)
        return {
            "league_id": f"blg_{secrets.token_hex(4)}",
            "league_code": f"LG-{random.randint(100, 999)}",
            "name": f"{league_format} {random.choice(['Fall', 'Winter', 'Spring', 'Summer', 'Ramadan', 'Corporate'])} Season",
            "alley_id": alley.get("alley_id"),
            "alley_name": alley.get("name"),
            "city": alley.get("city"),
            "league_format": league_format,
            "handicap_system": random.choice(["90% of 200", "80% of 210", "90% of 220", "Scratch", "Bonus pins", "Custom"]),
            "base_average": random.choice([160, 170, 180, 190, 200, 210]),
            "teams_count": teams,
            "players_per_team": random.choice([3, 4, 5]),
            "players_total": teams * random.choice([3, 4, 5]),
            "weeks_total": weeks,
            "weeks_completed": random.randint(0, weeks),
            "games_per_night": random.choice([2, 3, 4]),
            "league_night": random.choice(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]),
            "start_time": random.choice(["18:00", "19:00", "19:30", "20:00", "20:30", "21:00"]),
            "season_start_date": (date.today() - timedelta(days=random.randint(0, 120))).isoformat(),
            "season_end_date": (date.today() + timedelta(days=random.randint(7, 180))).isoformat(),
            "team_fee": round(fee * random.choice([3, 4, 5]), 2),
            "per_player_fee": fee,
            "currency": "SAR",
            "prize_pool": round(random.uniform(500, 15000), 2),
            "first_place_prize": round(random.uniform(500, 8000), 2),
            "trophies": random.choice([True, True, False]),
            "awards_night": random.choice([True, True, False]),
            "sanctioned": random.choice([False, False, True]),
            "youth_league": "Youth" in league_format,
            "senior_league": "Senior" in league_format,
            "mixed_gender": "Mixed" in league_format or random.choice([False, True]),
            "registration_open": random.choice([False, True]),
            "rainout_policy": "League cancelled sessions are rescheduled.",
            "standings": [{"rank": i + 1, "team_name": random.choice(["Strike Force", "Pin Crushers", "Lucky Strikes", "Split Happens", "The Spares", "Holy Rollers"]), "points": random.randint(10, 60)} for i in range(min(3, teams))],
            "rules": random.sample(["USBC rules apply", "3 games per night", "Handicap based on 21-game average", "Substitutes allowed with captain approval", "Forfeit after 15 minutes", "No food on lanes"], k=random.randint(2, 4)),
            "organizer_name": self._person(),
            "contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "status": status or random.choice(["registration_open", "active", "active", "completed", "cancelled", "planning"]),
            "notes": random.choice(["", "Corporate teams welcome", "Great for beginners", "Strong competition", "Prizes every week", "Youth scheme available"]),
        }

    @keyword("Generate Bowling Shoe Rental")
    def generate_bowling_shoe_rental(self, alley=None, bowler=None, shoe_size=None, status=None):
        """Generates a bowling shoe rental with size, condition, deposit, fee, return and status.

        Arguments:
        - ``alley`` (default ``None``): Optional alley value; the default or a generated value is used when omitted.
        - ``bowler`` (default ``None``): Optional bowler value; the default or a generated value is used when omitted.
        - ``shoe_size`` (default ``None``): Optional shoe size value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``alley_id``, ``alley_name``, ``city``, ``bowler_id``, ``bowler_name``, ``phone``, ``shoe_size``, ``shoe_type``, ``condition_out``, ``condition_in``, ``rented_at``, ``returned_at``, ``returned``, ``fee``, ``deposit``, ``deposit_refunded``, ``late_fee``, ``damage_fee``, ``damage_notes``, ``socks_required``, ``socks_sold``, ``socks_fee``, ``payment_method``, ``payment_status``, ``currency``, ``cashier_name``, ``sanitized``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bowling Shoe Rental |
        """
        alley = alley or self.generate_bowling_alley()
        bowler = bowler or self.generate_bowler(city=alley.get("city"))
        shoe_size = str(shoe_size) if shoe_size is not None else random.choice(alley.get("shoe_sizes_available", self.SHOE_SIZES))
        rented = self._now() - timedelta(minutes=random.randint(30, 240))
        returned = random.choice([False, False, False, True])
        fee = round(float(alley.get("shoe_rental_price", 10)) * random.uniform(0.9, 1.1), 2)
        deposit = round(random.uniform(0, 50), 2)
        return {
            "rental_id": f"bshr_{secrets.token_hex(5)}",
            "rental_number": f"SH-{rented.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "alley_id": alley.get("alley_id"),
            "alley_name": alley.get("name"),
            "city": alley.get("city"),
            "bowler_id": bowler.get("bowler_id"),
            "bowler_name": bowler.get("name"),
            "phone": bowler.get("phone"),
            "shoe_size": shoe_size,
            "shoe_type": random.choice(["House Shoe", "Premium Shoe", "Kids Shoe", "Shoe Covers"]),
            "condition_out": random.choice(["good", "good", "fair", "new", "worn"]),
            "condition_in": random.choice([None, "good", "good", "fair", "worn", "damaged"]),
            "rented_at": self._iso(rented),
            "returned_at": self._iso(rented + timedelta(minutes=random.randint(60, 180))) if returned else None,
            "returned": returned,
            "fee": fee,
            "deposit": deposit,
            "deposit_refunded": deposit if returned and random.choice([True, True, False]) else 0.0,
            "late_fee": round(random.uniform(0, 20), 2) if not returned and random.choice([False, True]) else 0.0,
            "damage_fee": round(random.uniform(0, 100), 2) if returned and random.choice([False, False, True]) else 0.0,
            "damage_notes": random.choice([None, None, None, "Lace broken", "Sole separating", "Scuff marks"]),
            "socks_required": True,
            "socks_sold": random.choice([False, True]),
            "socks_fee": round(random.uniform(5, 15), 2) if random.choice([False, True]) else 0.0,
            "payment_method": random.choice(["Cash", "Mada", "Apple Pay", "Credit Card", "Lane Tab"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "currency": "SAR",
            "cashier_name": self._person(),
            "sanitized": random.choice([True, True, False]),
            "status": status or ("returned" if returned else random.choice(["rented", "rented", "overdue", "lost", "damaged", "cancelled"])),
            "notes": random.choice(["", "Customer requested half size up", "Kids shoes with velcro", "Returned on time", "Second rental this visit", "Shoe spray requested"]),
        }

    @keyword("Generate Bowling Pro Shop Sale")
    def generate_bowling_pro_shop_sale(self, alley=None, bowler=None, items_count=None, status=None):
        """Generates a bowling pro shop sale with items, drilling service, totals, payment and status.

        Arguments:
        - ``alley`` (default ``None``): Optional alley value; the default or a generated value is used when omitted.
        - ``bowler`` (default ``None``): Optional bowler value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sale_id``, ``sale_number``, ``alley_id``, ``alley_name``, ``city``, ``bowler_id``, ``customer_name``, ``customer_phone``, ``items``, ``items_count``, ``drilling_service``, ``drilling_fee``, ``drilling_specs``, ``ball_weight``, ``ball_brand``, ``fitting_performed``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``sold_by``, ``special_order``, ``special_order_eta_days``, ``loyalty_points_earned``, ``warranty_days``, ``returns_allowed``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bowling Pro Shop Sale |
        """
        alley = alley or self.generate_bowling_alley()
        bowler = bowler or self.generate_bowler(city=alley.get("city"))
        count = int(items_count) if items_count is not None else random.randint(1, 3)
        items = []
        for _ in range(count):
            product = random.choice(self.PRODUCTS)
            qty = random.randint(1, 2)
            price = round(random.uniform(25, 950) if product == "Bowling Ball" else random.uniform(15, 350), 2)
            items.append({"product": product, "quantity": qty, "unit_price": price, "line_total": round(qty * price, 2)})
        drilling = random.choice([False, True])
        drilling_fee = round(random.uniform(60, 180), 2) if drilling else 0.0
        subtotal = round(sum(i["line_total"] for i in items) + drilling_fee, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        return {
            "sale_id": f"bps_{secrets.token_hex(5)}",
            "sale_number": f"BPS-{date.today().strftime('%y%m%d')}-{random.randint(100, 999)}",
            "alley_id": alley.get("alley_id"),
            "alley_name": alley.get("name"),
            "city": alley.get("city"),
            "bowler_id": bowler.get("bowler_id"),
            "customer_name": bowler.get("name"),
            "customer_phone": bowler.get("phone"),
            "items": items,
            "items_count": sum(i["quantity"] for i in items),
            "drilling_service": drilling,
            "drilling_fee": drilling_fee,
            "drilling_specs": random.choice([None, None, "Right hand - 15 lb - fingertip", "Left hand - 14 lb - conventional", "Two-hand - 15 lb - thumbless", "Right hand - 13 lb - fingertip"]) if drilling else None,
            "ball_weight": random.choice(self.BALL_WEIGHTS),
            "ball_brand": random.choice(self.BALL_BRANDS),
            "fitting_performed": drilling and random.choice([False, True]),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Gift Card", "Tabby Installments"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid"]),
            "sold_by": self._person(),
            "special_order": random.choice([False, False, True]),
            "special_order_eta_days": random.randint(3, 14) if random.choice([False, True]) else None,
            "loyalty_points_earned": int(total / 10),
            "warranty_days": random.choice([0, 30, 60, 90]),
            "returns_allowed": random.choice([True, True, False]),
            "status": status or random.choice(["completed", "completed", "completed", "completed", "special_order", "pending", "refunded", "cancelled"]),
            "notes": random.choice(["", "Ball drilled same day", "Customer brought own ball for plugging", "Gift purchase", "Junior bowler discount", "Restock shoes"]),
        }
