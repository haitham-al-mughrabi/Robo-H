import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MiniGolfDataGenerator:
    """
    Robot Framework library for mini-golf test data: courses, holes, players,
    bookings, games, equipment rentals, tournaments and memberships.

    Examples:
    | ${course}= | Generate Mini Golf Course | city=Riyadh |
    | ${hole}= | Generate Mini Golf Hole | course=${course} |
    | ${booking}= | Generate Mini Golf Booking | course=${course} | player=${player} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    COURSE_THEMES = ["Tropical Adventure", "Space Galaxy", "Pirate Cove", "Jurassic Park", "Ancient Egypt", "Fantasy Castle", "Under the Sea", "Desert Oasis", "Jungle Safari", "Candy Land", "Glow-in-the-Dark", "Sports Stadium", "Wild West", "Winter Wonderland", "Hollywood", "Carnival"]
    HOLE_TYPES = ["Straight", "L-Shape", "U-Turn", "Loop", "Ramp", "Bridge", "Tunnel", "Windmill", "Water Hazard", "Sand Trap", "Moving Obstacle", "Spiral", "Volcano", "Moving Bridge", "Split Path", "Island Green"]
    PLAYER_LEVELS = ["Beginner", "Beginner", "Casual", "Intermediate", "Advanced", "Pro", "Mini Golf Champion"]
    DIFFICULTIES = ["Easy", "Easy", "Medium", "Medium", "Hard", "Expert"]
    CLUB_TYPES = ["Standard Putter", "Kids Putter", "Left-Handed Putter", "Oversize Putter", "Glow Putter", "Collector Putter"]
    BALL_COLORS = ["Red", "Blue", "Green", "Yellow", "Orange", "Pink", "Purple", "White", "Glow Green", "Glow Blue"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COURSE_NAMES = ["Putt Putt Palace", "Mini Golf Kingdom", "Crazy Golf", "Paradise Putt", "Hole in One Park", "Glow Golf", "Safari Mini Golf", "Adventure Putt"]
    OBSTACLES = ["Windmill blades", "Moving dinosaur", "Pirate ship", "Rotating beam", "Water fountain", "Loop ramp", "Volcano eruption", "Bridge gate", "Spinning log", "Rocket launch", "Skull rock", "Tiki statues"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(MiniGolfDataGenerator.FIRST_NAMES)} {random.choice(MiniGolfDataGenerator.LAST_NAMES)}"

    @keyword("Get Mini Golf Course Themes")
    def get_mini_golf_course_themes(self):
        """Returns supported mini-golf course themes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Mini Golf Course Themes |
        """
        return list(self.COURSE_THEMES)

    @keyword("Get Mini Golf Hole Types")
    def get_mini_golf_hole_types(self):
        """Returns supported mini-golf hole types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Mini Golf Hole Types |
        """
        return list(self.HOLE_TYPES)

    @keyword("Generate Mini Golf Course")
    def generate_mini_golf_course(self, name=None, city=None, status=None):
        """Generates a mini-golf course with theme, holes, obstacles, pricing, amenities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``course_id``, ``course_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``instagram_handle``, ``opened_year``, ``area_sqm``, ``theme``, ``secondary_theme``, ``holes_count``, ``hole_types``, ``par_total``, ``indoor``, ``outdoor``, ``covered``, ``glow_golf``, ``night_golf``, ``course_difficulty``, ``obstacles_count``, ``signature_obstacle``, ``moving_obstacles_count``, ``water_features``, ``sand_traps``, ``lighting``, ``seating_areas``, ``shade_cover``, ``cafe``, ``ice_cream_kiosk``, ``vending_machines``, ``arcade``, ``party_area``, ``mini_golf_shop``, ``rental_putters_count``, ``rental_balls_count``, ``kids_putters_count``, ``left_handed_putters``, ``adult_price``, ``child_price``, ``family_pack_price``, ``group_price_per_person``, ``party_package_price``, ``membership_monthly_price``, ``currency``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``wheelchair_accessible``, ``parking_spaces``, ``staff_count``, ``average_play_minutes``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mini Golf Course |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COURSE_NAMES)} {city}"
        holes = random.randint(9, 36)
        return {
            "course_id": f"mgco_{secrets.token_hex(4)}",
            "course_code": f"MG-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@minigolf.example.sa",
            "website": f"https://www.minigolf_{secrets.token_hex(2)}.example.sa",
            "instagram_handle": f"@minigolf_{city.lower()}_{random.randint(10, 99)}",
            "opened_year": random.randint(2005, 2024),
            "area_sqm": round(random.uniform(600, 8000), 1),
            "theme": random.choice(self.COURSE_THEMES),
            "secondary_theme": random.choice([None, None, random.choice(self.COURSE_THEMES)]),
            "holes_count": holes,
            "hole_types": random.sample(self.HOLE_TYPES, k=random.randint(6, 12)),
            "par_total": holes * random.choice([2, 3, 3, 3, 4]),
            "indoor": random.choice([True, False]),
            "outdoor": random.choice([True, False]),
            "covered": random.choice([True, False]),
            "glow_golf": random.choice([False, False, True]),
            "night_golf": random.choice([True, True, False]),
            "course_difficulty": random.choice(self.DIFFICULTIES),
            "obstacles_count": random.randint(holes, holes * 3),
            "signature_obstacle": random.choice(self.OBSTACLES),
            "moving_obstacles_count": random.randint(0, 12),
            "water_features": random.choice([True, True, False]),
            "sand_traps": random.choice([True, True, False]),
            "lighting": random.choice(["LED", "Floodlights", "Glow", "Ambient", "Mixed"]),
            "seating_areas": random.choice([True, True, False]),
            "shade_cover": random.choice([True, False]),
            "cafe": random.choice([True, True, False]),
            "ice_cream_kiosk": random.choice([True, False]),
            "vending_machines": random.choice([True, False]),
            "arcade": random.choice([False, False, True]),
            "party_area": random.choice([True, True, False]),
            "mini_golf_shop": random.choice([True, False]),
            "rental_putters_count": random.randint(20, 150),
            "rental_balls_count": random.randint(60, 400),
            "kids_putters_count": random.randint(5, 40),
            "left_handed_putters": random.randint(0, 10),
            "adult_price": round(random.uniform(25, 65), 2),
            "child_price": round(random.uniform(15, 40), 2),
            "family_pack_price": round(random.uniform(80, 200), 2),
            "group_price_per_person": round(random.uniform(20, 50), 2),
            "party_package_price": round(random.uniform(250, 1200), 2),
            "membership_monthly_price": round(random.uniform(79, 299), 2),
            "currency": "SAR",
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([False, False, True]),
            "parking_spaces": random.randint(10, 150),
            "staff_count": random.randint(3, 30),
            "average_play_minutes": random.choice([45, 60, 75, 90, 120]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 3000),
            "opening_hours": random.choice(["10:00-23:00", "10:00-00:00", "11:00-23:00", "12:00-01:00", "10:00-22:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "seasonal", "renovation", "closed"]),
            "notes": random.choice(["", "Great for families", "Glow golf nights", "Birthday parties popular", "Challenging back nine", "Course for kids", "New obstacles installed"]),
        }

    @keyword("Generate Mini Golf Hole")
    def generate_mini_golf_hole(self, course=None, hole_type=None, status=None):
        """Generates a mini-golf hole with number, par, obstacle, dimensions, difficulty and status.

        Arguments:
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``hole_type`` (default ``None``): Optional hole type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``hole_id``, ``hole_number``, ``hole_code``, ``course_id``, ``course_name``, ``city``, ``hole_type``, ``theme_element``, ``par``, ``difficulty``, ``length_m``, ``width_m``, ``green_shape``, ``turf_color``, ``turf_condition``, ``obstacle``, ``moving_obstacle``, ``obstacle_speed``, ``water_hazard``, ``sand_trap``, ``ramp``, ``tunnel``, ``loop_de_loop``, ``bumper_rails``, ``cup_diameter_mm``, ``cup_condition``, ``cup_lip_damage``, ``flag_color``, ``flag_condition``, ``lighting_present``, ``glow_elements``, ``signed_par``, ``course_record_shots``, ``course_record_player``, ``average_score``, ``ace_probability_percent``, ``maintenance_required``, ``maintenance_notes``, ``last_inspection_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mini Golf Hole |
        """
        course = course or self.generate_mini_golf_course()
        hole_type = hole_type or random.choice(course.get("hole_types", self.HOLE_TYPES))
        if hole_type not in self.HOLE_TYPES:
            hole_type = "Straight"
        number = random.randint(1, int(course.get("holes_count", 18) or 18))
        par = random.choice([2, 2, 3, 3, 3, 4, 5])
        return {
            "hole_id": f"mghl_{secrets.token_hex(4)}",
            "hole_number": number,
            "hole_code": f"H-{number:02d}",
            "course_id": course.get("course_id"),
            "course_name": course.get("name"),
            "city": course.get("city"),
            "hole_type": hole_type,
            "theme_element": random.choice(self.OBSTACLES),
            "par": par,
            "difficulty": random.choice(self.DIFFICULTIES),
            "length_m": round(random.uniform(4, 25), 1),
            "width_m": round(random.uniform(1.2, 3.5), 1),
            "green_shape": random.choice(["Round", "Square", "Kidney", "Peanut", "Island", "Dog Bone", "L-Shape"]),
            "turf_color": random.choice(["Green", "Forest Green", "Blue", "Purple", "Glow Green", "Red"]),
            "turf_condition": random.choice(["excellent", "good", "good", "fair", "needs_replacement"]),
            "obstacle": random.choice(self.OBSTACLES),
            "moving_obstacle": random.choice([True, True, False]),
            "obstacle_speed": random.choice(["Slow", "Medium", "Fast"]) if random.choice([False, True]) else None,
            "water_hazard": random.choice([True, True, False]) if hole_type in ("Water Hazard", "Loop", "Island Green") or random.choice([False, False, True]) else False,
            "sand_trap": random.choice([True, False]) if hole_type == "Sand Trap" or random.choice([False, False, True]) else False,
            "ramp": random.choice([True, True, False]) if hole_type in ("Ramp", "Bridge", "Volcano") or random.choice([False, True]) else False,
            "tunnel": hole_type == "Tunnel" or random.choice([False, False, True]),
            "loop_de_loop": hole_type == "Loop" or random.choice([False, False, False, True]),
            "bumper_rails": random.choice([True, True, False]),
            "cup_diameter_mm": random.choice([100, 108, 115]),
            "cup_condition": random.choice(["clean", "clean", "worn", "blocked"]),
            "cup_lip_damage": random.choice([False, False, False, True]),
            "flag_color": random.choice(["Red", "Blue", "Yellow", "White", "Green", "Orange", "Pink"]),
            "flag_condition": random.choice(["good", "good", "faded", "missing"]),
            "lighting_present": random.choice([True, True, False]),
            "glow_elements": random.choice([False, False, True]) if course.get("glow_golf") else False,
            "signed_par": par,
            "course_record_shots": random.randint(1, max(2, par)),
            "course_record_player": self._person(),
            "average_score": round(random.uniform(par, par + 1.8), 1),
            "ace_probability_percent": round(random.uniform(1, 25), 1),
            "maintenance_required": random.choice([False, False, False, True]),
            "maintenance_notes": random.choice([None, None, None, "Obstacle motor noisy", "Turf loose near cup", "Water pump slow", "Flag pole bent"]),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "status": status or random.choice(["open", "open", "open", "open", "maintenance", "closed", "seasonal"]),
            "notes": random.choice(["", "Fan favorite hole", "Tricky obstacle", "Easy hole", "Great photo spot", "Signature hole", "New obstacle"]),
        }

    @keyword("Generate Mini Golf Player")
    def generate_mini_golf_player(self, name=None, skill_level=None, city=None, status=None):
        """Generates a mini-golf player with level, stats, preferences, contacts and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``skill_level`` (default ``None``): Optional skill level value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``skill_level``, ``handedness``, ``putter_preference``, ``ball_color``, ``preferred_course_theme``, ``favorite_hole_type``, ``rounds_played``, ``rounds_won``, ``best_score``, ``best_score_course``, ``holes_in_one``, ``average_score``, ``average_putts_per_hole``, ``favorite_obstacle``, ``least_favorite_obstacle``, ``plays_with_family``, ``plays_dates``, ``plays_in_group``, ``usual_group_size``, ``own_putter``, ``own_glow_ball``, ``preferred_time``, ``has_membership``, ``membership_tier``, ``loyalty_points``, ``birthday``, ``preferred_contact``, ``emergency_contact``, ``emergency_phone``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Mini Golf Player |
        """
        name = name or self._person()
        skill_level = skill_level or random.choice(self.PLAYER_LEVELS)
        if skill_level not in self.PLAYER_LEVELS:
            skill_level = "Casual"
        city = city or random.choice(self.CITIES)
        age = random.randint(4, 75)
        rounds = random.randint(0, 300)
        return {
            "player_id": f"mgpl_{secrets.token_hex(4)}",
            "player_number": f"MG-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"player_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "skill_level": skill_level,
            "handedness": random.choice(["Right-handed", "Right-handed", "Right-handed", "Left-handed"]),
            "putter_preference": random.choice(self.CLUB_TYPES),
            "ball_color": random.choice(self.BALL_COLORS),
            "preferred_course_theme": random.choice(self.COURSE_THEMES),
            "favorite_hole_type": random.choice(self.HOLE_TYPES),
            "rounds_played": rounds,
            "rounds_won": random.randint(0, rounds),
            "best_score": random.randint(28, 90) if rounds else None,
            "best_score_course": random.choice(self.COURSE_NAMES) if rounds else None,
            "holes_in_one": random.randint(0, 40),
            "average_score": random.randint(35, 85) if rounds else None,
            "average_putts_per_hole": round(random.uniform(1.4, 3.0), 1),
            "favorite_obstacle": random.choice(self.OBSTACLES),
            "least_favorite_obstacle": random.choice(self.OBSTACLES),
            "plays_with_family": random.choice([True, True, False]),
            "plays_dates": random.choice([False, False, True]),
            "plays_in_group": random.choice([True, True, False]),
            "usual_group_size": random.randint(1, 6),
            "own_putter": random.choice([False, False, True]),
            "own_glow_ball": random.choice([False, False, True]),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Night", "Weekend"]),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(["Basic", "Silver", "Gold", "VIP", "Family", "Student", "Junior"]) if random.choice([False, True]) else None,
            "loyalty_points": random.randint(0, 4000),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Birthday party", "School", "Google"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "Family player", "Loves glow golf", "Very competitive", "Kids birthday regular", "Mini golf champion", "Collects scorecards"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Mini Golf Booking")
    def generate_mini_golf_booking(self, course=None, player=None, days_from_now=None, status=None):
        """Generates a mini-golf booking with date, players, rentals, price, payment and status.

        Arguments:
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``course_id``, ``course_name``, ``city``, ``player_id``, ``player_name``, ``player_phone``, ``booking_date``, ``start_time``, ``start_at``, ``end_at``, ``players_count``, ``adult_count``, ``child_count``, ``group_type``, ``private_course``, ``glow_golf``, ``putter_rentals``, ``kids_putters``, ``golf_ball_rentals``, ``scorecard_app``, ``birthday_party``, ``birthday_name``, ``corporate_company``, ``adult_price``, ``child_price``, ``base_price``, ``putters_fee``, ``ball_fee``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``checked_in``, ``checked_in_at``, ``completed``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Mini Golf Booking |
        """
        course = course or self.generate_mini_golf_course()
        player = player or self.generate_mini_golf_player(city=course.get("city"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 0, 1, 2, 3, 5, 7]))
        hour = random.randint(10, 22)
        players_count = random.randint(1, 8)
        has_children = random.choice([True, False])
        adult_count = max(1, players_count - (random.randint(1, max(1, players_count - 1)) if has_children else 0))
        child_count = players_count - adult_count
        adult_price = float(course.get("adult_price", 45))
        child_price = float(course.get("child_price", 25))
        base = round(adult_count * adult_price + child_count * child_price, 2)
        putters = random.randint(0, players_count)
        putters_fee = round(putters * random.uniform(5, 15), 2) if putters else 0.0
        ball_rental = random.choice([0, 0, players_count])
        ball_fee = round(ball_rental * 5.0, 2)
        subtotal = round(base + putters_fee + ball_fee, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"mgbk_{secrets.token_hex(5)}",
            "booking_reference": f"MGB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "course_id": course.get("course_id"),
            "course_name": course.get("name"),
            "city": course.get("city"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "player_phone": player.get("phone"),
            "booking_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=int(course.get("average_play_minutes", 90) or 90))),
            "players_count": players_count,
            "adult_count": adult_count,
            "child_count": child_count,
            "group_type": random.choice(["Family", "Friends", "Couple", "Birthday Group", "School Group", "Corporate Group", "Solo"]),
            "private_course": random.choice([False, False, True]) if players_count > 5 else False,
            "glow_golf": bool(course.get("glow_golf", False)) and random.choice([False, True]),
            "putter_rentals": putters,
            "kids_putters": random.randint(0, child_count) if has_children else 0,
            "golf_ball_rentals": ball_rental,
            "scorecard_app": random.choice([True, True, False]),
            "birthday_party": random.choice([False, False, True]),
            "birthday_name": self._person() if random.choice([False, True]) else None,
            "corporate_company": random.choice([None, None, "Gulf Tech", "Saudi Retail Group"]) if random.choice([False, True]) else None,
            "adult_price": adult_price,
            "child_price": child_price,
            "base_price": base,
            "putters_fee": putters_fee,
            "ball_fee": ball_fee,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "PUTT10", "FAMILY15", "GLOW20"]),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Walk-in", "Website", "Phone", "App", "WhatsApp"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 30))) if day <= date.today() and random.choice([False, True]) else None,
            "completed": random.choice([True, True, False]) if day < date.today() else None,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "notes": random.choice(["", "Family with kids", "Birthday group", "Glow session", "School trip", "Couple date", "Corporate team"]),
            "status": status or random.choice(["pending", "confirmed", "confirmed", "checked_in", "playing", "completed", "completed", "cancelled", "no_show"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Mini Golf Game")
    def generate_mini_golf_game(self, booking=None, course=None, player=None):
        """Generates a mini-golf game scorecard with players, hole scores, totals, winner and status.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``game_id``, ``game_code``, ``booking_id``, ``booking_reference``, ``course_id``, ``course_name``, ``city``, ``game_date``, ``start_time``, ``duration_minutes``, ``holes_played``, ``course_par``, ``players_count``, ``players``, ``scorecards``, ``winner_name``, ``winning_score``, ``runner_up_name``, ``winning_margin``, ``best_round_score``, ``average_score``, ``holes_in_one_total``, ``double_bogeys_total``, ``bogeys_total``, ``birdies_total``, ``pars_total``, ``mulligans_used``, ``glow_round``, ``weather``, ``photos_taken``, ``group_photo``, ``customer_satisfaction``, ``rebooked``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mini Golf Game |
        """
        booking = booking or self.generate_mini_golf_booking()
        course = course or {"course_id": booking.get("course_id"), "name": booking.get("course_name"), "city": booking.get("city"), "holes_count": 18, "par_total": 54}
        player = player or {"player_id": booking.get("player_id"), "name": booking.get("player_name")}
        players_count = int(booking.get("players_count", 2) or 2)
        names = [player.get("name")] + [self._person() for _ in range(max(0, min(players_count, 5) - 1))]
        holes_count = int(course.get("holes_count", 18) or 18)
        scores = []
        for name in names:
            hole_scores = [random.randint(1, 6) for _ in range(min(holes_count, 18))]
            total = sum(hole_scores)
            scores.append({"player_name": name, "hole_scores": hole_scores, "total": total, "par": total - random.randint(-5, 12), "aces": sum(1 for s in hole_scores if s == 1)})
        scores.sort(key=lambda item: item["total"])
        return {
            "game_id": f"mggm_{secrets.token_hex(5)}",
            "game_code": f"MGG-{random.randint(100000, 999999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "course_id": course.get("course_id"),
            "course_name": course.get("name"),
            "city": course.get("city"),
            "game_date": booking.get("booking_date"),
            "start_time": booking.get("start_time"),
            "duration_minutes": random.choice([45, 60, 75, 90, 120]),
            "holes_played": min(holes_count, 18),
            "course_par": int(course.get("par_total", 54) or 54),
            "players_count": len(scores),
            "players": [s["player_name"] for s in scores],
            "scorecards": scores,
            "winner_name": scores[0]["player_name"],
            "winning_score": scores[0]["total"],
            "runner_up_name": scores[1]["player_name"] if len(scores) > 1 else None,
            "winning_margin": scores[0]["total"] - (scores[1]["total"] if len(scores) > 1 else scores[0]["total"]),
            "best_round_score": scores[0]["total"],
            "average_score": round(sum(s["total"] for s in scores) / max(1, len(scores)), 1),
            "holes_in_one_total": sum(s["aces"] for s in scores),
            "double_bogeys_total": random.randint(0, 20),
            "bogeys_total": random.randint(0, 40),
            "birdies_total": random.randint(0, 15),
            "pars_total": random.randint(0, 30),
            "mulligans_used": random.randint(0, 6),
            "glow_round": bool(booking.get("glow_golf", False)),
            "weather": random.choice(["Indoor", "Sunny", "Hot", "Evening", "Windy", "Cool"]),
            "photos_taken": random.randint(0, 15),
            "group_photo": random.choice([False, False, True]),
            "customer_satisfaction": random.choice([None, None, 4, 5, 5]),
            "rebooked": random.choice([False, False, True]),
            "currency": "SAR",
            "status": random.choice(["completed", "completed", "completed", "completed", "abandoned", "cancelled"]),
            "notes": random.choice(["", "Close game", "Hole in one!", "Kids loved it", "Rain interrupted", "Glow round", "Birthday group"]),
        }

    @keyword("Generate Mini Golf Equipment Rental")
    def generate_mini_golf_equipment_rental(self, course=None, player=None, club_type=None, status=None):
        """Generates mini-golf equipment rental with putter/ball, size, deposit, fee, return and status.

        Arguments:
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``club_type`` (default ``None``): Optional club type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``course_id``, ``course_name``, ``city``, ``player_id``, ``player_name``, ``phone``, ``club_type``, ``club_number``, ``club_length_in``, ``club_color``, ``grip_condition``, ``ball_color``, ``balls_rented``, ``glow_ball``, ``scorecard_rented``, ``pencil_rented``, ``rented_at``, ``returned_at``, ``returned``, ``condition_out``, ``condition_in``, ``fee``, ``deposit``, ``deposit_paid``, ``deposit_refunded``, ``damage_fee``, ``damage_notes``, ``missing_balls``, ``late_fee``, ``payment_method``, ``payment_status``, ``currency``, ``staff_name``, ``sanitized``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mini Golf Equipment Rental |
        """
        course = course or self.generate_mini_golf_course()
        player = player or self.generate_mini_golf_player(city=course.get("city"))
        club_type = club_type or random.choice(self.CLUB_TYPES)
        if club_type not in self.CLUB_TYPES:
            club_type = "Standard Putter"
        rented = self._now() - timedelta(minutes=random.randint(30, 180))
        returned = random.choice([False, False, False, True])
        fee = round(random.uniform(5, 20), 2)
        deposit = round(random.uniform(0, 50), 2)
        return {
            "rental_id": f"mgrt_{secrets.token_hex(5)}",
            "rental_number": f"MGR-{rented.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "course_id": course.get("course_id"),
            "course_name": course.get("name"),
            "city": course.get("city"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "phone": player.get("phone"),
            "club_type": club_type,
            "club_number": f"P-{random.randint(1, 150):03d}",
            "club_length_in": random.choice([31, 32, 33, 34, 35, 36]),
            "club_color": random.choice(["Black", "Silver", "Blue", "Red", "Green", "Glow"]),
            "grip_condition": random.choice(["good", "good", "worn", "needs_replacement"]),
            "ball_color": random.choice(self.BALL_COLORS),
            "balls_rented": random.randint(1, 4),
            "glow_ball": random.choice([False, False, True]) if course.get("glow_golf") else False,
            "scorecard_rented": random.choice([True, True, False]),
            "pencil_rented": random.choice([True, True, False]),
            "rented_at": self._iso(rented),
            "returned_at": self._iso(rented + timedelta(minutes=random.randint(45, 120))) if returned else None,
            "returned": returned,
            "condition_out": random.choice(["excellent", "good", "good", "fair"]),
            "condition_in": random.choice([None, "excellent", "good", "fair", "damaged"]),
            "fee": fee,
            "deposit": deposit,
            "deposit_paid": deposit if random.choice([True, True, False]) else 0.0,
            "deposit_refunded": deposit if returned and random.choice([True, True, False]) else 0.0,
            "damage_fee": round(random.uniform(0, 60), 2) if returned and random.choice([False, False, True]) else 0.0,
            "damage_notes": random.choice([None, None, None, "Putter head scratched", "Ball lost", "Grip torn", "Putter bent"]),
            "missing_balls": random.randint(0, 2),
            "late_fee": round(random.uniform(0, 15), 2) if not returned and random.choice([False, True]) else 0.0,
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "currency": "SAR",
            "staff_name": self._person(),
            "sanitized": random.choice([True, True, False]),
            "status": status or ("returned" if returned else random.choice(["rented", "rented", "rented", "overdue", "damaged", "lost", "cancelled"])),
            "notes": random.choice(["", "Child putter requested", "Left-handed putter", "Glow ball", "Family group", "Returned on time"]),
        }

    @keyword("Generate Mini Golf Tournament")
    def generate_mini_golf_tournament(self, course=None, days_from_now=None, status=None):
        """Generates a mini-golf tournament with format, schedule, players, prizes, results and status.

        Arguments:
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``name``, ``course_id``, ``course_name``, ``city``, ``tournament_date``, ``start_time``, ``duration_hours``, ``format``, ``holes_played``, ``players_max``, ``players_registered``, ``teams_count``, ``entry_fee``, ``currency``, ``prize_pool``, ``first_prize``, ``second_prize``, ``third_prize``, ``trophies``, ``medals``, ``certificates``, ``glow_round``, ``shotgun_start``, ``caddies``, ``spectators_allowed``, ``live_leaderboard``, ``registration_deadline``, ``checkin_minutes``, ``age_min``, ``skill_division``, ``sponsor``, ``organizer_name``, ``organizer_phone``, ``winner_name``, ``runner_up_name``, ``winning_score``, ``holes_in_one_count``, ``results_published``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mini Golf Tournament |
        """
        course = course or self.generate_mini_golf_course()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 30]))
        players = random.randint(16, 120)
        fee = round(random.uniform(30, 150), 2)
        return {
            "tournament_id": f"mgtn_{secrets.token_hex(4)}",
            "tournament_code": f"MGT-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{course.get('name')} {random.choice(['Putt Championship', 'Mini Golf Open', 'Ace Cup', 'Masters of Putt', 'Family Tournament', 'Glow Golf Cup'])} {day.year}",
            "course_id": course.get("course_id"),
            "course_name": course.get("name"),
            "city": course.get("city"),
            "tournament_date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "14:00", "16:00", "18:00"]),
            "duration_hours": random.choice([3, 4, 5, 6]),
            "format": random.choice(["Stroke Play", "Match Play", "Team Scramble", "Two-Person Best Ball", "Skins Game", "Knockout", "Family Team"]),
            "holes_played": random.choice([9, 18, 27, 36]),
            "players_max": players * 2,
            "players_registered": players,
            "teams_count": random.randint(4, 30),
            "entry_fee": fee,
            "currency": "SAR",
            "prize_pool": round(random.uniform(500, 12000), 2),
            "first_prize": round(random.uniform(300, 5000), 2),
            "second_prize": round(random.uniform(150, 2500), 2),
            "third_prize": round(random.uniform(50, 1000), 2),
            "trophies": random.choice([True, True, False]),
            "medals": random.choice([True, True, False]),
            "certificates": random.choice([True, True, False]),
            "glow_round": bool(course.get("glow_golf", False)) and random.choice([False, True]),
            "shotgun_start": random.choice([True, False]),
            "caddies": random.choice([False, False, True]),
            "spectators_allowed": random.choice([True, True, False]),
            "live_leaderboard": random.choice([True, True, False]),
            "registration_deadline": (day - timedelta(days=random.randint(1, 10))).isoformat(),
            "checkin_minutes": random.choice([15, 20, 30]),
            "age_min": random.choice([5, 7, 10, 12, 16, 18]),
            "skill_division": random.choice(["Beginner", "Intermediate", "Advanced", "Family", "Corporate", "Open"]),
            "sponsor": random.choice([None, "Local Ice Cream Brand", "Sports Store", "Energy Drink Brand"]),
            "organizer_name": self._person(),
            "organizer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "winner_name": self._person() if day < date.today() else None,
            "runner_up_name": self._person() if day < date.today() else None,
            "winning_score": random.randint(28, 72) if day < date.today() else None,
            "holes_in_one_count": random.randint(0, 15) if day < date.today() else 0,
            "results_published": random.choice([False, True]) if day <= date.today() else False,
            "photos_count": random.randint(0, 50) if day <= date.today() else 0,
            "status": status or ("completed" if day < date.today() else random.choice(["announced", "registration_open", "registration_open", "entries_closed", "scheduled", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Family friendly", "Glow golf final", "Great prizes", "Kids division", "Corporate teams welcome", "Leaderboard live"]),
        }

    @keyword("Generate Mini Golf Membership")
    def generate_mini_golf_membership(self, course=None, player=None, tier=None, status=None):
        """Generates a mini-golf membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``course_id``, ``course_name``, ``city``, ``player_id``, ``player_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``free_rounds_included``, ``free_rounds_used``, ``discount_percent``, ``free_club_rental``, ``priority_booking``, ``free_glow_round``, ``party_discount_percent``, ``free_guest_passes``, ``free_ice_cream``, ``birthday_round_free``, ``family_members_count``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Family``, ``Student``, ``Junior``.

        Example:
        | ${result}= | Generate Mini Golf Membership |
        """
        course = course or self.generate_mini_golf_course()
        player = player or self.generate_mini_golf_player(city=course.get("city"))
        tier = tier or random.choice(["Basic", "Silver", "Gold", "VIP", "Family", "Student", "Junior"])
        price_map = {"Basic": 99, "Silver": 199, "Gold": 349, "VIP": 599, "Family": 499, "Student": 79, "Junior": 69}
        price = round(float(price_map.get(tier, 199)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"mgms_{secrets.token_hex(5)}",
            "membership_number": f"MGM-{random.randint(100000, 999999)}",
            "course_id": course.get("course_id"),
            "course_name": course.get("name"),
            "city": course.get("city"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "phone": player.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "free_rounds_included": {"Basic": 1, "Silver": 2, "Gold": 4, "VIP": 999, "Family": 6, "Student": 2, "Junior": 2}.get(tier, 2),
            "free_rounds_used": random.randint(0, 4),
            "discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 20, "Family": 15, "Student": 10, "Junior": 10}.get(tier, 10),
            "free_club_rental": tier in ("Gold", "VIP", "Family", "Junior") or random.choice([False, True]),
            "priority_booking": tier in ("Gold", "VIP", "Family"),
            "free_glow_round": random.choice([False, False, True]),
            "party_discount_percent": random.choice([0, 10, 15, 20]),
            "free_guest_passes": random.randint(0, 3),
            "free_ice_cream": random.choice([False, False, True]),
            "birthday_round_free": random.choice([True, True, False]),
            "family_members_count": random.randint(2, 5) if tier == "Family" else 1,
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 900), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Family membership", "Glow golf fan", "Birthday party regular", "VIP member", "Kids love it", "Weekend regular"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }
