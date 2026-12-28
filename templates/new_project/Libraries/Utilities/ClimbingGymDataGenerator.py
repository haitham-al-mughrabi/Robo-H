import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ClimbingGymDataGenerator:
    """
    Robot Framework library for climbing-gym test data: gyms, walls, routes,
    members, day passes, classes, gear rentals and competitions.

    Examples:
    | ${gym}= | Generate Climbing Gym | city=Riyadh |
    | ${route}= | Generate Climbing Route | wall=${wall} | grade=V4 |
    | ${booking}= | Generate Climbing Day Pass | gym=${gym} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    WALL_TYPES = ["Bouldering Wall", "Top-Rope Wall", "Lead Climbing Wall", "Speed Wall", "Training Board", "Campus Board", "Auto-Belay Wall", "Kids Wall", "Outdoor Wall", "Competition Wall"]
    GRADES_BOULDERING = ["V0", "V1", "V2", "V3", "V4", "V5", "V6", "V7", "V8", "V9", "V10", "VB", "V0-", "V0+", "V1-", "V1+", "V2-", "V2+"]
    GRADES_ROPE = ["5.5", "5.6", "5.7", "5.8", "5.9", "5.10a", "5.10b", "5.10c", "5.10d", "5.11a", "5.11b", "5.11c", "5.11d", "5.12a", "5.12b", "5.12c", "5.12d", "5.13a"]
    GRADES_FRENCH = ["4a", "4b", "4c", "5a", "5b", "5c", "6a", "6a+", "6b", "6b+", "6c", "6c+", "7a", "7a+", "7b", "7b+", "7c"]
    ROUTE_TYPES = ["Boulder", "Top Rope", "Lead", "Auto-Belay", "Speed", "Traverse", "Project", "Slab", "Overhang", "Vertical", "Arête", "Crack", "Compression", "Coordination"]
    HOLDS = ["Jugs", "Crimps", "Slopers", "Pinches", "Pockets", "Edges", "Volumes", "Underclings", "Sidepulls", "Foot chips", "Macros"]
    SETTERS = ["Head Setter", "Route Setter", "Assistant Setter", "Guest Setter"]
    MEMBERSHIP_TYPES = ["Monthly", "Annual", "Student", "Family", "Day Pass", "10-Visit Punch", "Couple", "Corporate", "Youth"]
    CLASS_LEVELS = ["Intro to Climbing", "Beginner Bouldering", "Top Rope Basics", "Lead Climbing", "Technique & Footwork", "Movement Basics", "Kettlebell for Climbers", "Strength & Conditioning", "Youth Climbing", "Women's Climbing", "Competitive Training", "Outdoor Preparation"]
    DAY_PASS_STATUSES = ["active", "active", "checked_in", "used", "expired", "cancelled", "refunded"]
    COMPETITION_STATUSES = ["announced", "registration_open", "registration_open", "entries_closed", "scheduled", "in_progress", "completed", "cancelled"]
    GEAR_TYPES = ["Climbing Shoes", "Harness", "Chalk Bag", "Belay Device", "Quickdraw Set", "Helmet", "Crash Pad", "Chalk", "Brush", "Rope 60m", "Rope 70m", "Belay Glasses"]
    WALL_SECTIONS = ["Main Bouldering", "Upstairs Bouldering", "Lead Wall", "Top Rope Wall", "Auto-Belay Lane", "Training Area", "Kids Zone", "Competition Wall", "Outdoor Wall"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    GYM_NAMES = ["Vertical Limit", "Climb House", "The Boulder Project", "Peak District Gym", "Rock Alive", "Summit Gym", "Altitude Climbing", "Grip & Go"]
    ROUTE_NAMES = ["Blue Lightning", "Crimson Dyno", "Desert Heat", "Moon Flake", "Sandstorm", "Tiny Toes", "Sloper Master", "Pocket Rocket", "Crimp Fest", "The Arete", "Power Prow", "Kneebar King", "Dyno Dave", "Final Pitch", "Beginner's Luck"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ClimbingGymDataGenerator.FIRST_NAMES)} {random.choice(ClimbingGymDataGenerator.LAST_NAMES)}"

    @keyword("Get Climbing Wall Types")
    def get_climbing_wall_types(self):
        """Returns supported climbing wall types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Climbing Wall Types |
        """
        return list(self.WALL_TYPES)

    @keyword("Get Climbing Route Grades")
    def get_climbing_route_grades(self):
        """Returns supported climbing route grades across bouldering and rope scales.

        Arguments:
        No arguments.

        Returns:
        Supported value(s) returned by the keyword.

        Example:
        | ${values}= | Get Climbing Route Grades |
        """
        return list(self.GRADES_BOULDERING) + list(self.GRADES_ROPE) + list(self.GRADES_FRENCH)

    @keyword("Generate Climbing Gym")
    def generate_climbing_gym(self, name=None, city=None, status=None):
        """Generates a climbing gym with walls, facilities, membership pricing, classes and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``gym_id``, ``gym_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``opened_year``, ``facility_area_sqm``, ``climbing_surface_sqm``, ``walls_count``, ``wall_types``, ``bouldering_walls``, ``rope_walls``, ``auto_belays``, ``top_rope_lanes``, ``lead_lanes``, ``speed_wall``, ``speed_wall_certified``, ``training_area``, ``training_equipment``, ``routes_count``, ``boulder_problems_count``, ``rope_routes_count``, ``routes_reset_frequency_weeks``, ``last_reset_date``, ``next_reset_date``, ``shop``, ``cafe``, ``locker_rooms``, ``showers``, ``sauna``, ``kids_area``, ``yoga_studio``, ``gym_area``, ``parking_spaces``, ``day_pass_price``, ``monthly_membership_price``, ``annual_membership_price``, ``student_price``, ``class_price``, ``gear_rental_price``, ``currency``, ``staff_count``, ``instructors_count``, ``route_setters_count``, ``belayers_available``, ``members_count``, ``opening_hours``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Climbing Gym |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.GYM_NAMES)} {city}"
        walls = random.randint(1, 5)
        return {
            "gym_id": f"clgym_{secrets.token_hex(4)}",
            "gym_code": f"CG-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"climb_{secrets.token_hex(3)}@climbinggym.example.sa",
            "opened_year": random.randint(2015, 2024),
            "facility_area_sqm": round(random.uniform(300, 3000), 1),
            "climbing_surface_sqm": round(random.uniform(100, 1800), 1),
            "walls_count": walls,
            "wall_types": random.sample(self.WALL_TYPES, k=random.randint(3, 7)),
            "bouldering_walls": random.randint(1, 3),
            "rope_walls": random.randint(1, 3),
            "auto_belays": random.randint(0, 12),
            "top_rope_lanes": random.randint(0, 20),
            "lead_lanes": random.randint(0, 16),
            "speed_wall": random.choice([True, False]),
            "speed_wall_certified": random.choice([False, True]),
            "training_area": random.choice([True, True, True, False]),
            "training_equipment": random.sample(["Campus Board", "Hangboard", "MoonBoard", "Kilter Board", "Tension Board", "System Board", "Campus edges", "Gymnastic rings", "Treadmill", "Kettlebells"], k=random.randint(2, 6)),
            "routes_count": random.randint(40, 350),
            "boulder_problems_count": random.randint(30, 250),
            "rope_routes_count": random.randint(10, 100),
            "routes_reset_frequency_weeks": random.choice([2, 3, 4, 6]),
            "last_reset_date": (date.today() - timedelta(days=random.randint(0, 14))).isoformat(),
            "next_reset_date": (date.today() + timedelta(days=random.randint(1, 21))).isoformat(),
            "shop": random.choice([True, False]),
            "cafe": random.choice([True, False]),
            "locker_rooms": random.choice([True, True, False]),
            "showers": random.choice([True, True, False]),
            "sauna": random.choice([False, False, True]),
            "kids_area": random.choice([True, True, False]),
            "yoga_studio": random.choice([True, False]),
            "gym_area": random.choice([True, False]),
            "parking_spaces": random.randint(10, 250),
            "day_pass_price": round(random.uniform(60, 180), 2),
            "monthly_membership_price": round(random.uniform(350, 900), 2),
            "annual_membership_price": round(random.uniform(3000, 8500), 2),
            "student_price": round(random.uniform(250, 600), 2),
            "class_price": round(random.uniform(80, 220), 2),
            "gear_rental_price": round(random.uniform(25, 90), 2),
            "currency": "SAR",
            "staff_count": random.randint(4, 35),
            "instructors_count": random.randint(1, 12),
            "route_setters_count": random.randint(1, 5),
            "belayers_available": random.choice([True, True, False]),
            "members_count": random.randint(50, 3000),
            "opening_hours": random.choice(["06:00-23:00", "07:00-23:30", "08:00-22:00", "09:00-23:00", "06:00-00:00"]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 1800),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Friendly beginner routes", "New bouldering wall", "Great route setting", "Hosts competitions", "Strong coaching program", "Open late"]),
        }

    @keyword("Generate Climbing Wall")
    def generate_climbing_wall(self, gym=None, wall_type=None, status=None):
        """Generates a climbing wall with type, surface, routes, overhang, safety and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``wall_type`` (default ``None``): Optional wall type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``wall_id``, ``wall_code``, ``name``, ``gym_id``, ``gym_name``, ``city``, ``wall_type``, ``wall_section``, ``surface_area_sqm``, ``height_m``, ``max_route_length_m``, ``width_m``, ``angle_degrees``, ``overhang_level``, ``surface_material``, ``wall_color``, ``texture``, ``hold_count``, ``volume_count``, ``holds_brands``, ``topout``, ``auto_belay``, ``auto_belay_units``, ``top_rope_anchors``, ``lead_anchors``, ``lighting``, ``adjustable_angle``, ``adjustable_angle_settings``, ``routes_count``, ``last_set_date``, ``next_reset_date``, ``safety_mat``, ``mat_condition``, ``inspection_date``, ``inspection_passed``, ``accessibility``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Climbing Wall |
        """
        gym = gym or self.generate_climbing_gym()
        wall_type = wall_type or random.choice(self.WALL_TYPES)
        if wall_type not in self.WALL_TYPES:
            wall_type = "Bouldering Wall"
        return {
            "wall_id": f"clw_{secrets.token_hex(4)}",
            "wall_code": f"WL-{random.randint(1, 99):02d}",
            "name": random.choice(["Main Boulder Wall", "Upstairs Boulder", "North Lead Wall", "Competition Wall", "Kids Wall", "Auto-Belay Wall", "Training Wall"]),
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "city": gym.get("city"),
            "wall_type": wall_type,
            "wall_section": random.choice(self.WALL_SECTIONS),
            "surface_area_sqm": round(random.uniform(20, 400), 1),
            "height_m": round(random.uniform(2.5, 12.0), 1),
            "max_route_length_m": round(random.uniform(3.0, 22.0), 1),
            "width_m": round(random.uniform(3.0, 35.0), 1),
            "angle_degrees": random.choice([-15, 0, 5, 10, 15, 20, 25, 30, 35, 45, 60, 90, 100, 110, 120]),
            "overhang_level": random.choice(["slab", "vertical", "mild_overhang", "overhang", "roof", "cave"]),
            "surface_material": random.choice(["Plywood + texture", "Fiberglass panels", "Concrete", "Composite", "Modular panels"]),
            "wall_color": random.choice(["Grey", "White", "Black", "Wood", "Blue", "Multicolor"]),
            "texture": random.choice(["smooth", "light texture", "medium texture", "rough", "real rock texture"]),
            "hold_count": random.randint(60, 1200),
            "volume_count": random.randint(0, 60),
            "holds_brands": random.sample(["Cheeta", "Snap", "Kilter", "Rock Candy", "Aragon", "Boulder Cactus", "Legacy", "Local Maker"], k=random.randint(1, 3)),
            "topout": wall_type == "Bouldering Wall" or random.choice([False, False, True]),
            "auto_belay": wall_type == "Auto-Belay Wall" or random.choice([False, True]),
            "auto_belay_units": random.randint(0, 8) if random.choice([False, True]) else 0,
            "top_rope_anchors": random.randint(0, 20) if "Top-Rope" in wall_type or random.choice([False, True]) else 0,
            "lead_anchors": random.randint(0, 20) if "Lead" in wall_type or random.choice([False, True]) else 0,
            "lighting": random.choice(["LED", "Spotlights", "Natural", "Mixed"]),
            "adjustable_angle": random.choice([False, False, True]),
            "adjustable_angle_settings": random.sample([0, 15, 30, 45], k=random.randint(0, 3)) if random.choice([False, False, True]) else [],
            "routes_count": random.randint(5, 60),
            "last_set_date": (date.today() - timedelta(days=random.randint(0, 14))).isoformat(),
            "next_reset_date": (date.today() + timedelta(days=random.randint(1, 21))).isoformat(),
            "safety_mat": random.choice([True, True, False]) if "Bouldering" in wall_type else None,
            "mat_condition": random.choice(["excellent", "good", "good", "fair"]) if "Bouldering" in wall_type else None,
            "inspection_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "inspection_passed": random.choice([True, True, False]),
            "accessibility": random.choice(["stairs_only", "elevator", "ground_floor"]),
            "status": status or random.choice(["open", "open", "open", "open", "setting", "maintenance", "closed"]),
            "notes": random.choice(["", "New holds installed", "Setting in progress", "Great for beginners", "Competition wall", "Needs mat repair"]),
        }

    @keyword("Generate Climbing Route")
    def generate_climbing_route(self, wall=None, grade=None, status=None):
        """Generates a climbing route/boulder with grade, color, setter, holds, attempts, rating and status.

        Arguments:
        - ``wall`` (default ``None``): Optional wall value; the default or a generated value is used when omitted.
        - ``grade`` (default ``None``): Optional grade value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``route_id``, ``route_code``, ``name``, ``wall_id``, ``wall_name``, ``gym_id``, ``gym_name``, ``city``, ``route_type``, ``grade``, ``grade_system``, ``french_grade``, ``is_boulder``, ``color``, ``color_hold_scheme``, ``wall_angle_degrees``, ``terrain``, ``route_length_m``, ``bolt_count``, ``hold_types``, ``hold_count``, ``volume_count``, ``movement_style``, ``crux_move``, ``height_dependent``, ``setter_name``, ``setter_role``, ``set_date``, ``next_reset_date``, ``setting_time_hours``, ``maintenance_hours``, ``avg_rating``, ``ratings_count``, ``rating_count``, ``ascents_count``, ``attempts_count``, ``send_rate_percent``, ``flash_count``, ``project_count``, ``avg_attempts_to_send``, ``benchmark_route``, ``competition_use``, ``gym_grade_verified``, ``featured``, ``new_route``, ``hazard_note``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Climbing Route |
        """
        wall = wall or self.generate_climbing_wall()
        wall_type = wall.get("wall_type", "Bouldering Wall")
        is_bouldering = "Bouldering" in wall_type or "Training" in wall_type
        if grade is None:
            grade = random.choice(self.GRADES_BOULDERING) if is_bouldering else random.choice(self.GRADES_ROPE)
        elif not isinstance(grade, str):
            grade = str(grade)
        is_boulder = is_bouldering or grade.upper().startswith("V")
        return {
            "route_id": f"clrt_{secrets.token_hex(4)}",
            "route_code": f"R-{random.randint(1, 999):03d}",
            "name": random.choice(self.ROUTE_NAMES),
            "wall_id": wall.get("wall_id"),
            "wall_name": wall.get("name"),
            "gym_id": wall.get("gym_id"),
            "gym_name": wall.get("gym_name"),
            "city": wall.get("city"),
            "route_type": random.choice(["Boulder"] if is_boulder else ["Top Rope", "Lead", "Auto-Belay"]) if random.choice([True, False]) else random.choice(self.ROUTE_TYPES),
            "grade": grade,
            "grade_system": "V-scale" if grade.upper().startswith("V") else "YDS",
            "french_grade": random.choice(self.GRADES_FRENCH),
            "is_boulder": is_boulder,
            "color": random.choice(["Red", "Blue", "Green", "Yellow", "Purple", "Orange", "Pink", "Black", "White", "Mint", "Grey"]),
            "color_hold_scheme": random.choice(["solid color holds", "color-coded tape", "matching volumes"]),
            "wall_angle_degrees": wall.get("angle_degrees", random.choice([0, 15, 30, 45])),
            "terrain": random.choice(["Slab", "Vertical", "Overhang", "Roof", "Arête", "Compression", "Crack", "Traverse"]),
            "route_length_m": round(random.uniform(2.5, 12.0), 1) if is_boulder else round(random.uniform(8.0, 25.0), 1),
            "bolt_count": random.randint(0, 12) if not is_boulder else 0,
            "hold_types": random.sample(self.HOLDS, k=random.randint(2, 5)),
            "hold_count": random.randint(6, 45),
            "volume_count": random.randint(0, 6),
            "movement_style": random.sample(["Dyno", "Heel hook", "Toe hook", "Kneebar", "Bat hang", "Sloper compression", "Crimp ladder", "Pocket pulling", "Ridge climbing", "Rockover"], k=random.randint(1, 3)),
            "crux_move": random.choice(["Big dyno", "Long move", "Hard crimps", "Sloper sequence", "Foot swap", "Kneebar rest", "Heel hook", "Campus move"]),
            "height_dependent": random.choice([False, False, True]),
            "setter_name": self._person(),
            "setter_role": random.choice(self.SETTERS),
            "set_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "next_reset_date": (date.today() + timedelta(days=random.randint(7, 42))).isoformat(),
            "setting_time_hours": round(random.uniform(0.5, 6.0), 1),
            "maintenance_hours": round(random.uniform(0.5, 4.0), 1),
            "avg_rating": round(random.uniform(3.0, 5.0), 1),
            "ratings_count": random.randint(0, 500),
            "rating_count": random.randint(0, 500),
            "ascents_count": random.randint(0, 2000),
            "attempts_count": random.randint(0, 6000),
            "send_rate_percent": round(random.uniform(10, 85), 1),
            "flash_count": random.randint(0, 300),
            "project_count": random.randint(0, 80),
            "avg_attempts_to_send": round(random.uniform(1.0, 14.0), 1),
            "benchmark_route": random.choice([False, False, True]),
            "competition_use": random.choice([False, False, True]),
            "gym_grade_verified": random.choice([True, True, False]),
            "featured": random.choice([False, False, True]),
            "new_route": random.choice([False, False, True]),
            "hazard_note": random.choice([None, None, None, "Loose hold", "Spinner hold", "Volume edge sharp", "Needs brushing", "Volume detached"]),
            "status": status or random.choice(["active", "active", "active", "active", "new", "featured", "scheduled_removal", "removed", "damaged"]),
            "notes": random.choice(["", "Fun dyno", "Good warmup climb", "Sandbagged grade", "Popular with members", "Needs new tape", "Reset soon"]),
        }

    @keyword("Generate Climbing Member")
    def generate_climbing_member(self, gym=None, name=None, membership_type=None, status=None):
        """Generates a climbing gym member with tier, visits, climbing interests, gear and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``membership_type`` (default ``None``): Optional membership type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``member_id``, ``member_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``guardian_name``, ``guardian_phone``, ``gym_id``, ``gym_name``, ``city``, ``phone``, ``email``, ``membership_type``, ``membership_price``, ``currency``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``visits_count``, ``visits_this_month``, ``preferred_climbing``, ``preferred_wall``, ``bouldering_level``, ``rope_level``, ``french_level``, ``years_climbing``, ``indoor_outdoor``, ``belay_certified``, ``lead_certified``, ``lead_belay_certified``, ``owns_gear``, ``gear_items``, ``shoe_size_eu``, ``height_cm``, ``weight_kg``, ``training_interest``, ``classes_attended``, ``competitions_entered``, ``favorite_route``, ``guest_passes``, ``locker_number``, ``payment_method``, ``payment_status``, ``waiver_signed``, ``photo_consent``, ``referral_source``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Climbing Member |
        """
        gym = gym or self.generate_climbing_gym()
        name = name or self._person()
        membership_type = membership_type or random.choice(self.MEMBERSHIP_TYPES)
        if membership_type not in self.MEMBERSHIP_TYPES:
            membership_type = "Monthly"
        age = random.randint(5, 72)
        start = date.today() - timedelta(days=random.randint(5, 400))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "member_id": f"clmem_{secrets.token_hex(4)}",
            "member_number": f"CM-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 364))).isoformat(),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "city": gym.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"member_{secrets.token_hex(3)}@example.sa",
            "membership_type": membership_type,
            "membership_price": round(random.uniform(250, 900), 2),
            "currency": "SAR",
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "visits_count": random.randint(1, 250),
            "visits_this_month": random.randint(0, 24),
            "preferred_climbing": random.choice(["Bouldering", "Top Rope", "Lead", "Auto-Belay", "Mixed"]),
            "preferred_wall": random.choice(self.WALL_SECTIONS),
            "bouldering_level": random.choice(self.GRADES_BOULDERING[:10]),
            "rope_level": random.choice(self.GRADES_ROPE[:12]),
            "french_level": random.choice(self.GRADES_FRENCH[:12]),
            "years_climbing": round(random.uniform(0, 20), 1),
            "indoor_outdoor": random.choice(["indoor_only", "both", "outdoor_focused", "beginner"]),
            "belay_certified": random.choice([True, True, False]),
            "lead_certified": random.choice([True, False]),
            "lead_belay_certified": random.choice([True, False]),
            "owns_gear": random.choice([True, True, False]),
            "gear_items": random.sample(["Climbing shoes", "Harness", "Chalk bag", "Belay device", "Quickdraws", "Helmet", "Rope", "Crash pad", "Brush"], k=random.randint(0, 5)),
            "shoe_size_eu": random.choice([35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46]),
            "height_cm": random.randint(120, 200),
            "weight_kg": random.randint(25, 120),
            "training_interest": random.sample(["Fingerboard", "Strength", "Flexibility", "Technique", "Competition", "Outdoor trips", "Yoga"], k=random.randint(0, 3)),
            "classes_attended": random.randint(0, 40),
            "competitions_entered": random.randint(0, 12),
            "favorite_route": random.choice(self.ROUTE_NAMES),
            "guest_passes": random.randint(0, 3),
            "locker_number": f"L-{random.randint(1, 200):03d}" if random.choice([False, False, True]) else None,
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "waiver_signed": random.choice([True, True, True, False]),
            "photo_consent": random.choice([True, True, False]),
            "referral_source": random.choice(["Friend", "Instagram", "Google", "Walk-in", "Class", "Competition"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "frozen", "paused", "cancelled"])),
            "notes": random.choice(["", "Strong boulderer", "Prefers morning sessions", "New climber", "Aspiring competitor", "Leads often", "Family membership"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 500))),
        }

    @keyword("Generate Climbing Day Pass")
    def generate_climbing_day_pass(self, gym=None, visitor_name=None, visit_date=None, status=None):
        """Generates a climbing day pass with visitor, pass type, price, addons, rules and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``visitor_name`` (default ``None``): Optional visitor name override.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``pass_id``, ``pass_number``, ``gym_id``, ``gym_name``, ``city``, ``visitor_name``, ``visitor_phone``, ``visitor_email``, ``age``, ``is_first_visit``, ``visit_date``, ``valid_from``, ``valid_until``, ``pass_type``, ``climbing_access``, ``price``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``qr_code``, ``wristband_number``, ``waiver_signed``, ``orientation_completed``, ``belay_certified``, ``rental_shoes``, ``rental_harness``, ``chalk_included``, ``locker_rented``, ``checked_in``, ``checked_in_at``, ``converted_to_membership``, ``staff_member``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Climbing Day Pass |
        """
        gym = gym or self.generate_climbing_gym()
        visitor_name = visitor_name or self._person()
        day = date.fromisoformat(str(visit_date)[:10]) if visit_date else date.today() + timedelta(days=random.choice([-3, 0, 0, 0, 1, 2, 5]))
        pass_type = random.choice(["Standard Day Pass", "Student Day Pass", "Kids Day Pass", "Family Day Pass", "Gear Rental + Pass", "Belay Intro + Pass"])
        base = float(gym.get("day_pass_price", 100))
        price = round(base * random.uniform(0.8, 1.3), 2)
        extras = []
        extra_total = 0.0
        for extra, cost in random.sample([("Climbing shoes rental", 35), ("Harness rental", 25), ("Chalk bag rental", 15), ("Chalk ball", 10), ("Intro belay lesson", 80), ("Locker rental", 20), ("Towel", 10)], k=random.randint(0, 3)):
            extras.append({"extra": extra, "price": float(cost)})
            extra_total += cost
        subtotal = round(price + extra_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        return {
            "pass_id": f"cldp_{secrets.token_hex(5)}",
            "pass_number": f"CDP-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "city": gym.get("city"),
            "visitor_name": visitor_name,
            "visitor_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "visitor_email": f"visitor_{secrets.token_hex(3)}@example.sa",
            "age": random.randint(5, 72),
            "is_first_visit": random.choice([True, True, False]),
            "visit_date": day.isoformat(),
            "valid_from": f"{day.isoformat()}T06:00:00+03:00",
            "valid_until": f"{day.isoformat()}T23:59:00+03:00",
            "pass_type": pass_type,
            "climbing_access": random.sample(["Bouldering", "Top Rope", "Auto-Belay", "Lead"], k=random.randint(1, 4)),
            "price": price,
            "extras": extras,
            "extras_total": round(extra_total, 2),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending"]),
            "qr_code": f"CLQR-{secrets.token_hex(5).upper()}",
            "wristband_number": f"WB-{random.randint(1000, 9999)}",
            "waiver_signed": random.choice([True, True, True, False]),
            "orientation_completed": random.choice([True, True, False]),
            "belay_certified": random.choice([True, False]),
            "rental_shoes": any("shoes" in e["extra"].lower() for e in extras),
            "rental_harness": any("harness" in e["extra"].lower() for e in extras),
            "chalk_included": any("chalk" in e["extra"].lower() for e in extras),
            "locker_rented": any("locker" in e["extra"].lower() for e in extras),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(hours=random.randint(1, 8))) if day <= date.today() and random.choice([True, False]) else None,
            "converted_to_membership": random.choice([False, False, False, True]),
            "staff_member": self._person(),
            "status": status or random.choice(self.DAY_PASS_STATUSES),
            "notes": random.choice(["", "First time climbing", "Visiting climber", "Wheelchair user in group", "Group of friends", "Birthday group"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(0, 24))),
        }

    @keyword("Generate Climbing Class")
    def generate_climbing_class(self, gym=None, instructor=None, level=None, days_from_now=None, status=None):
        """Generates a climbing class with level, coach, schedule, capacity, enrolled members and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``title``, ``gym_id``, ``gym_name``, ``city``, ``instructor_name``, ``instructor_certification``, ``class_date``, ``start_time``, ``duration_minutes``, ``capacity``, ``enrolled_count``, ``available_spots``, ``waitlist_count``, ``price``, ``currency``, ``level``, ``discipline``, ``age_min``, ``max_age``, ``gender_restriction``, ``gear_required``, ``gear_rental_included``, ``gear_rental_fee``, ``topics``, ``belay_certification_included``, ``assessment_included``, ``certificate_on_completion``, ``enrolled_members``, ``rating``, ``status``, ``notes``, ``name``, ``age``, ``paid``.

        Example:
        | ${result}= | Generate Climbing Class |
        """
        gym = gym or self.generate_climbing_gym()
        instructor = instructor or self._person()
        level = level or random.choice(self.CLASS_LEVELS)
        if level not in self.CLASS_LEVELS:
            level = "Intro to Climbing"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([7, 8, 9, 10, 11, 12, 16, 17, 18, 19, 20])
        capacity = random.randint(4, 14)
        enrolled = random.randint(0, capacity)
        duration = random.choice([60, 75, 90, 120])
        price = round(random.uniform(80, 240), 2)
        return {
            "class_id": f"clcls_{secrets.token_hex(5)}",
            "class_code": f"CLC-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "title": level,
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "city": gym.get("city"),
            "instructor_name": instructor,
            "instructor_certification": random.choice(["AMGA Certified", "IFMGA Guide", "Climbing Instructor Level 1", "Climbing Instructor Level 2", "Bouldering Coach", "Youth Coach"]),
            "class_date": day.isoformat(),
            "start_time": f"{hour:02d}:{random.choice(['00', '15', '30'])}",
            "duration_minutes": duration,
            "capacity": capacity,
            "enrolled_count": enrolled,
            "available_spots": capacity - enrolled,
            "waitlist_count": random.randint(0, 5),
            "price": price,
            "currency": "SAR",
            "level": level,
            "discipline": random.choice(["Bouldering", "Top Rope", "Lead", "Movement", "Conditioning", "Outdoor Prep", "Youth"]),
            "age_min": random.choice([5, 6, 8, 10, 12, 14, 16]),
            "max_age": random.choice([12, 14, 16, 17, 99]),
            "gender_restriction": random.choice(["Mixed", "Mixed", "Mixed", "Women only", "Youth only"]),
            "gear_required": random.sample(["Climbing shoes", "Harness", "Chalk bag", "Belay device", "Helmet"], k=random.randint(1, 4)),
            "gear_rental_included": random.choice([True, True, False]),
            "gear_rental_fee": round(random.uniform(0, 60), 2),
            "topics": random.sample(["Footwork", "Body tension", "Flagging", "Heel hooks", "Sloper technique", "Belaying", "Lead falls", "Route reading", "Warm-up routine", "Injury prevention", "Dynamic movement", "Resting positions"], k=random.randint(2, 5)),
            "belay_certification_included": level in ("Top Rope Basics", "Lead Climbing"),
            "assessment_included": random.choice([False, False, True]),
            "certificate_on_completion": random.choice([False, False, True]),
            "enrolled_members": [{"name": self._person(), "age": random.randint(8, 55), "level": random.choice(self.GRADES_BOULDERING[:8]), "paid": random.choice([True, True, False])} for _ in range(min(3, max(0, enrolled)))],
            "rating": round(random.uniform(4.0, 5.0), 1) if day <= date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "full", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Bring water", "Rental shoes included", "Great for beginners", "Skill assessment at end", "Parents welcome"]),
        }

    @keyword("Generate Climbing Gear Rental")
    def generate_climbing_gear_rental(self, gym=None, member=None, gear_type=None, days=1, status=None):
        """Generates climbing gear rental with items, size, condition, deposit, fees and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``gear_type`` (default ``None``): Optional gear type override; a realistic value is chosen when omitted.
        - ``days`` (default ``1``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``gym_id``, ``gym_name``, ``city``, ``member_id``, ``member_name``, ``is_member``, ``gear_type``, ``gear_code``, ``brand``, ``size``, ``quantity``, ``condition_out``, ``condition_in``, ``rental_date``, ``due_date``, ``return_date``, ``days``, ``daily_rate``, ``rental_fee``, ``deposit_required``, ``deposit_paid``, ``deposit_refunded``, ``damage_fee``, ``late_fee``, ``damage_notes``, ``currency``, ``payment_method``, ``payment_status``, ``hygienized``, ``inspection_passed``, ``staff_member``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Climbing Gear Rental |
        """
        gym = gym or self.generate_climbing_gym()
        member = member or self.generate_climbing_member(gym=gym)
        gear_type = gear_type or random.choice(self.GEAR_TYPES)
        if gear_type not in self.GEAR_TYPES:
            gear_type = "Climbing Shoes"
        days = int(days) if days is not None else 1
        rent_date = date.today() - timedelta(days=random.randint(0, 2))
        daily = round(random.uniform(20, 80), 2)
        fee = round(daily * days, 2)
        deposit = round(random.uniform(0, 300), 2)
        damage_fee = round(random.uniform(0, 200), 2) if random.choice([False, False, False, True]) else 0.0
        late_fee = round(random.uniform(0, 80), 2) if random.choice([False, False, False, True]) else 0.0
        return {
            "rental_id": f"clgr_{secrets.token_hex(5)}",
            "rental_number": f"CGR-{rent_date.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "city": gym.get("city"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "is_member": random.choice([True, True, False]),
            "gear_type": gear_type,
            "gear_code": f"GR-{random.randint(1000, 9999)}",
            "brand": random.choice(["La Sportiva", "Scarpa", "Black Diamond", "Petzl", "Mad Rock", "Tenaya", "Ocun", "Edelrid", "Mammut", "Local Brand"]),
            "size": random.choice(["EU 36", "EU 37", "EU 38", "EU 39", "EU 40", "EU 41", "EU 42", "EU 43", "EU 44", "EU 45", "S", "M", "L", "XL", "One Size"]),
            "quantity": random.randint(1, 3),
            "condition_out": random.choice(["excellent", "good", "good", "fair"]),
            "condition_in": random.choice([None, "excellent", "good", "fair", "worn", "damaged"]),
            "rental_date": rent_date.isoformat(),
            "due_date": (rent_date + timedelta(days=days)).isoformat(),
            "return_date": (rent_date + timedelta(days=days)).isoformat() if random.choice([True, False]) else None,
            "days": days,
            "daily_rate": daily,
            "rental_fee": fee,
            "deposit_required": deposit,
            "deposit_paid": deposit if random.choice([True, False]) else 0.0,
            "deposit_refunded": deposit if random.choice([False, False, True]) else 0.0,
            "damage_fee": damage_fee,
            "late_fee": late_fee,
            "damage_notes": random.choice([None, None, None, "Scuffed toe rubber", "Torn harness loop", "Missing chalk bag brush", "Worn rope sheath"]),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "pending", "refunded"]),
            "hygienized": random.choice([True, True, False]),
            "inspection_passed": random.choice([True, True, False]),
            "staff_member": self._person(),
            "notes": random.choice(["", "First time renting", "Returned next day", "Deposit held", "Exchanged size", "Need to replace laces"]),
            "status": status or random.choice(["reserved", "picked_up", "out", "returned", "returned", "overdue", "damaged", "cancelled"]),
        }

    @keyword("Generate Climbing Competition")
    def generate_climbing_competition(self, gym=None, days_from_now=None, status=None):
        """Generates a climbing competition with format, categories, schedule, entries, prizes and status.

        Arguments:
        - ``gym`` (default ``None``): Optional gym value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``competition_id``, ``competition_code``, ``name``, ``gym_id``, ``gym_name``, ``city``, ``competition_date``, ``start_time``, ``duration_hours``, ``format``, ``disciplines``, ``categories``, ``min_age``, ``max_entries``, ``entries_count``, ``waitlist_count``, ``entry_fee``, ``currency``, ``prize_pool``, ``first_prize``, ``second_prize``, ``third_prize``, ``trophies``, ``medals``, ``merch_prizes``, ``sponsor``, ``routes_set``, ``route_setters``, ``judges_count``, ``volunteers_count``, ``registration_deadline``, ``checkin_opens_minutes``, ``spectators_allowed``, ``live_scoring``, ``live_stream``, ``world_ranking_event``, ``sanctioned_by``, ``isolation_zone``, ``weather``, ``organizer_name``, ``organizer_phone``, ``results_published``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Climbing Competition |
        """
        gym = gym or self.generate_climbing_gym()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 30]))
        entries = random.randint(5, 150)
        fee = round(random.uniform(30, 200), 2)
        return {
            "competition_id": f"clcmp_{secrets.token_hex(4)}",
            "competition_code": f"CMP-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{random.choice(['Riyadh Boulder Open', 'Desert Cup', 'Club Championship', 'Winter Boulder League', 'King of the Wall', 'Youth Climbing Cup', 'Community Competition'])} {day.year}",
            "gym_id": gym.get("gym_id"),
            "gym_name": gym.get("name"),
            "city": gym.get("city"),
            "competition_date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "11:00", "14:00", "16:00"]),
            "duration_hours": random.choice([3, 4, 5, 6, 8]),
            "format": random.choice(["Redpoint Format", "IFSC Format", "Qualification + Finals", "Team Event", "Blind Date Format", "Ladder League", "Fun Comp"]),
            "disciplines": random.sample(["Bouldering", "Top Rope", "Lead", "Speed", "Youth", "Paraclimbing"], k=random.randint(1, 3)),
            "categories": random.sample(["Youth A", "Youth B", "Youth C", "Junior", "Open", "Masters", "Beginner", "Intermediate", "Advanced", "Elite", "Women", "Men"], k=random.randint(2, 5)),
            "min_age": random.choice([8, 10, 12, 14, 16, 18]),
            "max_entries": random.choice([40, 60, 80, 100, 150, 200]),
            "entries_count": entries,
            "waitlist_count": random.randint(0, 20),
            "entry_fee": fee,
            "currency": "SAR",
            "prize_pool": round(random.uniform(0, 25000), 2),
            "first_prize": round(random.uniform(0, 8000), 2),
            "second_prize": round(random.uniform(0, 4000), 2),
            "third_prize": round(random.uniform(0, 1500), 2),
            "trophies": random.choice([True, True, False]),
            "medals": random.choice([True, True, False]),
            "merch_prizes": random.choice([True, False]),
            "sponsor": random.choice(["Climbing Gear Co.", "Local Sports Store", "Energy Bar Brand", "Riyadh Sports Council", "None"]),
            "routes_set": random.randint(15, 60),
            "route_setters": random.randint(1, 6),
            "judges_count": random.randint(2, 10),
            "volunteers_count": random.randint(2, 20),
            "registration_deadline": (day - timedelta(days=random.randint(1, 10))).isoformat(),
            "checkin_opens_minutes": random.choice([30, 45, 60]),
            "spectators_allowed": random.choice([True, True, False]),
            "live_scoring": random.choice([True, False]),
            "live_stream": random.choice([False, False, True]),
            "world_ranking_event": random.choice([False, False, True]),
            "sanctioned_by": random.choice(["National Federation", "International Federation", "Local", "None"]),
            "isolation_zone": random.choice([True, False]),
            "weather": random.choice(["indoor", "clear", "hot", "windy"]),
            "organizer_name": self._person(),
            "organizer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "results_published": random.choice([False, False, True]) if day <= date.today() else False,
            "photos_count": random.randint(0, 40) if day <= date.today() else 0,
            "status": status or ("completed" if day < date.today() else random.choice(self.COMPETITION_STATUSES)),
            "notes": random.choice(["", "Great atmosphere", "Beginner categories available", "Registration open", "National ranking event", "Live scoring on app"]),
        }
