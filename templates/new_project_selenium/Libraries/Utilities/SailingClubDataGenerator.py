import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SailingClubDataGenerator:
    """
    Robot Framework library for sailing-club test data: sailing clubs, boats,
    members, lesson bookings, charter bookings, boat maintenance records,
    memberships and invoices.

    Examples:
    | ${club}= | Generate Sailing Club | city=Jeddah |
    | ${boat}= | Generate Sailing Boat | club=${club} | boat_class=Keelboat |
    | ${booking}= | Generate Sailing Lesson Booking | club=${club} | boat=${boat} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    COURSE_TYPES = ["Intro to Sailing", "Dinghy Level 1", "Dinghy Level 2", "Keelboat Skipper", "Coastal Skipper", "Racing Clinic", "Spinnaker Handling", "Navigation Course", "VHF Radio Course", "First Aid at Sea", "Junior Sailing", "Women's Sailing Program", "Powerboat Level 2", "Island Cruise"]
    BOAT_CLASSES = ["Dinghy", "Laser", "Optimist", "RS Feva", "Hobie Cat", "Catamaran", "Keelboat", "Beneteau First 25", "Beneteau Oceanis 38", "Bavaria Cruiser", "J/80", "RIB", "Motorboat", "Fishing Boat"]
    BOAT_CONDITIONS = ["Excellent", "Good", "Fair", "Needs Maintenance", "Refit", "New"]
    MEMBERSHIP_TIERS = ["Social", "Sailing", "Crew", "Skipper", "Family", "Junior", "Student", "Corporate", "Life Member"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "underway", "completed", "completed", "cancelled", "weather_cancelled", "no_show"]
    WEATHER_CONDITIONS = ["Calm", "Light Wind", "Moderate Wind", "Strong Wind", "Gusty", "Clear", "Partly Cloudy", "Hazy", "Hot", "Squall Warning"]
    MAINTENANCE_TYPES = ["Hull Cleaning", "Antifouling Paint", "Engine Service", "Sail Repair", "Rigging Inspection", "Safety Equipment Check", "Battery Replacement", "Electronics Service", "Winch Service", "Trailer Service", "Full Refit", "VHF Radio Check"]
    CITIES = ["Jeddah", "Dammam", "Khobar", "AlUla", "Yanbu", "Jazan", "Riyadh", "Makkah"]
    COASTAL_AREAS = ["Jeddah Corniche", "Obhur Creek", "Dammam Corniche", "Half Moon Bay", "Yanbu Marina", "Al Khobar Waterfront", "Red Sea Marina", "King Abdullah Port"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Red Sea Sailing Club", "Jeddah Yacht Club", "Gulf Winds Sailing", "King Fahd Sailing Club", "Marina Bay Sailing Club", "Coral Sailing Club", "Compass Sailing Academy", "Blue Wave Sailing Club"]
    BOAT_NAMES = ["Sea Breeze", "Wind Dancer", "Coral Queen", "Captain's Dream", "Blue Horizon", "White Pearl", "Desert Wind", "Salty Dog", "Red Sea Spirit", "Southern Cross", "Moon Tide", "Trade Wind"]
    BOAT_MAKES = ["Beneteau", "Jeanneau", "Hanse", "Bavaria", "Lagoon", "Catalina", "Laser", "Hobie", "RS Sailing", "Yamaha", "Mercury"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SailingClubDataGenerator.FIRST_NAMES)} {random.choice(SailingClubDataGenerator.LAST_NAMES)}"

    @keyword("Get Sailing Club Course Types")
    def get_sailing_club_course_types(self):
        """Returns supported sailing club course types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Sailing Club Course Types |
        """
        return list(self.COURSE_TYPES)

    @keyword("Get Sailing Club Boat Classes")
    def get_sailing_club_boat_classes(self):
        """Returns supported sailing club boat classes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Sailing Club Boat Classes |
        """
        return list(self.BOAT_CLASSES)

    @keyword("Generate Sailing Club")
    def generate_sailing_club(self, name=None, city=None, status=None):
        """Generates a sailing club with marina, fleet, courses, facilities, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``commodore``, ``manager``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``founded_year``, ``marina_name``, ``marina_berths``, ``member_berths``, ``guest_berths``, ``dry_dock_spaces``, ``crane_capacity_tons``, ``boats_count``, ``boat_classes``, ``club_fleet_count``, ``private_boats_count``, ``instructors_count``, ``coaches_count``, ``members_count``, ``junior_members_count``, ``courses``, ``sailing_school``, ``junior_program``, ``women_program``, ``racing_team``, ``regattas_per_year``, ``race_committee``, ``clubhouse``, ``restaurant``, ``cafe``, ``bar``, ``pool``, ``changing_rooms``, ``showers``, ``boat_wash_area``, ``workshop``, ``fuel_dock``, ``slipway``, ``storage_racks``, ``parking_spaces``, ``sailing_season``, ``intro_course_price``, ``dinghy_course_price``, ``keelboat_course_price``, ``skipper_course_price``, ``membership_annual_price``, ``charter_half_day_price``, ``charter_full_day_price``, ``berth_monthly_price``, ``currency``, ``card_accepted``, ``online_booking``, ``languages``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sailing Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        boats = random.randint(3, 40)
        return {
            "club_id": f"slcl_{secrets.token_hex(4)}",
            "club_code": f"SC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "commodore": self._person(),
            "manager": self._person(),
            "city": city,
            "district": random.choice(self.COASTAL_AREAS),
            "address": f"{random.choice(['Corniche Road', 'Marina Road', 'Waterfront Avenue', 'Al Kurnaysh Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@sailingclub.example.sa",
            "website": f"https://www.sailing_{secrets.token_hex(2)}.example.sa",
            "founded_year": random.randint(1995, 2022),
            "marina_name": random.choice(["Red Sea Marina", "Obhur Marina", "King Abdullah Marina", "Coral Marina", "Gulf Marina"]),
            "marina_berths": random.randint(10, 250),
            "member_berths": random.randint(5, 120),
            "guest_berths": random.randint(2, 30),
            "dry_dock_spaces": random.randint(5, 80),
            "crane_capacity_tons": random.choice([5, 10, 20, 50, 100]),
            "boats_count": boats,
            "boat_classes": random.sample(self.BOAT_CLASSES, k=random.randint(4, 9)),
            "club_fleet_count": random.randint(2, 20),
            "private_boats_count": random.randint(0, 80),
            "instructors_count": random.randint(2, 20),
            "coaches_count": random.randint(1, 10),
            "members_count": random.randint(50, 1500),
            "junior_members_count": random.randint(0, 120),
            "courses": random.sample(self.COURSE_TYPES, k=random.randint(5, 11)),
            "sailing_school": random.choice([True, True, True, False]),
            "junior_program": random.choice([True, True, False]),
            "women_program": random.choice([True, False]),
            "racing_team": random.choice([True, True, False]),
            "regattas_per_year": random.randint(0, 12),
            "race_committee": random.choice([True, True, False]),
            "clubhouse": random.choice([True, True, False]),
            "restaurant": random.choice([True, False]),
            "cafe": random.choice([True, True, False]),
            "bar": random.choice([False, False, True]),
            "pool": random.choice([False, False, True]),
            "changing_rooms": random.choice([True, True, False]),
            "showers": random.choice([True, True, False]),
            "boat_wash_area": random.choice([True, False]),
            "workshop": random.choice([True, True, False]),
            "fuel_dock": random.choice([True, True, False]),
            "slipway": random.choice([True, True, False]),
            "storage_racks": random.randint(0, 80),
            "parking_spaces": random.randint(10, 200),
            "sailing_season": random.choice(["Year-round", "September - May", "October - April", "Year-round"]),
            "intro_course_price": round(random.uniform(250, 750), 2),
            "dinghy_course_price": round(random.uniform(1200, 3500), 2),
            "keelboat_course_price": round(random.uniform(3000, 9000), 2),
            "skipper_course_price": round(random.uniform(8000, 25000), 2),
            "membership_annual_price": round(random.uniform(1500, 8000), 2),
            "charter_half_day_price": round(random.uniform(800, 2500), 2),
            "charter_full_day_price": round(random.uniform(1500, 5000), 2),
            "berth_monthly_price": round(random.uniform(300, 1800), 2),
            "currency": "SAR",
            "card_accepted": random.choice([True, True, False]),
            "online_booking": random.choice([True, True, False]),
            "languages": random.sample(["Arabic", "English", "French"], k=random.randint(1, 2)),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1500),
            "opening_hours": random.choice(["06:00-22:00", "07:00-21:00", "24/7", "08:00-20:00", "06:00-20:00"]),
            "status": status or random.choice(["active", "active", "active", "active", "seasonal", "renovation", "closed"]),
            "notes": random.choice(["", "Great for beginners", "Strong junior program", "Red Sea racing", "Family friendly", "Full-service marina", "Women's sailing program"]),
        }

    @keyword("Generate Sailing Boat")
    def generate_sailing_boat(self, club=None, boat_class=None, status=None):
        """Generates a sailing boat with class, make, specs, safety equipment, condition and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``boat_class`` (default ``None``): Optional boat class value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``boat_id``, ``boat_code``, ``name``, ``boat_class``, ``club_id``, ``club_name``, ``city``, ``marina``, ``make``, ``model``, ``year``, ``hull_number``, ``registration_number``, ``flag``, ``length_m``, ``beam_m``, ``draft_m``, ``mast_height_m``, ``hull_material``, ``hull_color``, ``sail_area_sqm``, ``sail_count``, ``mainsail_condition``, ``jib_condition``, ``spinnaker``, ``engine_make``, ``engine_hours``, ``fuel_type``, ``max_capacity``, ``min_crew``, ``sailing_rating``, ``condition``, ``safety_equipment``, ``life_jackets_count``, ``vhf_radio``, ``gps_plotter``, ``autopilot``, ``depth_sounder``, ``tender_boat``, ``trailer_included``, ``insurance_policy``, ``insurance_expiry``, ``registration_expiry``, ``last_haul_out_date``, ``next_inspection_date``, ``flag_required``, ``owner_type``, ``owner_name``, ``hourly_rate``, ``charter_half_day_price``, ``charter_full_day_price``, ``currency``, ``available_for_lessons``, ``available_for_charter``, ``located_where``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sailing Boat |
        """
        club = club or self.generate_sailing_club()
        boat_class = boat_class or random.choice(club.get("boat_classes", self.BOAT_CLASSES))
        if boat_class not in self.BOAT_CLASSES:
            boat_class = "Keelboat"
        cruising = boat_class in ("Keelboat", "Beneteau First 25", "Beneteau Oceanis 38", "Bavaria Cruiser", "J/80", "Catamaran", "Hobie Cat")
        length = round(random.uniform(3.5, 15.0), 1) if cruising else round(random.uniform(2.3, 5.5), 1)
        return {
            "boat_id": f"slbt_{secrets.token_hex(4)}",
            "boat_code": f"BT-{random.randint(100, 999)}",
            "name": random.choice(self.BOAT_NAMES),
            "boat_class": boat_class,
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "marina": club.get("marina_name"),
            "make": random.choice(self.BOAT_MAKES),
            "model": random.choice(["First 25", "Sun Odyssey", "Pogo 30", "Cruiser 34", "Lagoon 40", "Laser 1", "Laser Radial", "470", "Hobie 16", "RS21", "J/80", "RIB 750"]),
            "year": random.randint(2005, 2026),
            "hull_number": f"HIN-{secrets.token_hex(4).upper()}",
            "registration_number": f"MAR-{random.randint(10000, 99999)}",
            "flag": "Saudi Arabia",
            "length_m": length,
            "beam_m": round(length * random.uniform(0.28, 0.4), 2),
            "draft_m": round(random.uniform(0.3, 2.2), 2),
            "mast_height_m": round(length * random.uniform(1.1, 1.4), 1),
            "hull_material": random.choice(["Fiberglass", "Wood", "Aluminum", "Carbon", "Composite", "Inflatable"]),
            "hull_color": random.choice(["White", "White", "Blue", "Red", "Grey", "Navy"]),
            "sail_area_sqm": round(length * random.uniform(3.2, 4.8), 1),
            "sail_count": random.randint(1, 5),
            "mainsail_condition": random.choice(["new", "good", "good", "fair", "needs_repair"]),
            "jib_condition": random.choice(["new", "good", "good", "fair", "needs_repair"]),
            "spinnaker": random.choice([False, False, True]),
            "engine_make": random.choice(["Yamaha", "Mercury", "Suzuki", "Honda", "Volvo Penta", "Yanmar", "None"]),
            "engine_hours": random.randint(0, 2500),
            "fuel_type": random.choice(["Gasoline", "Diesel", "Electric", "Sail Only"]),
            "max_capacity": random.randint(2, 12),
            "min_crew": random.randint(1, 4),
            "sailing_rating": random.choice(["Beginner-friendly", "Intermediate", "Advanced", "Racing", "Training"]),
            "condition": random.choice(self.BOAT_CONDITIONS),
            "safety_equipment": random.sample(["Life jackets", "First aid kit", "Flares", "Fire extinguisher", "VHF radio", "EPIRB", "Bilge pump", "Anchor", "GPS chartplotter", "Life raft"], k=random.randint(5, 9)),
            "life_jackets_count": random.randint(4, 20),
            "vhf_radio": random.choice([True, True, False]),
            "gps_plotter": random.choice([True, True, False]),
            "autopilot": cruising and random.choice([True, False]),
            "depth_sounder": random.choice([True, True, False]),
            "tender_boat": random.choice([False, False, True]) if cruising else False,
            "trailer_included": not cruising and random.choice([True, False]),
            "insurance_policy": f"MAR-INS-{random.randint(100000, 999999)}",
            "insurance_expiry": (date.today() + timedelta(days=random.randint(30, 500))).isoformat(),
            "registration_expiry": (date.today() + timedelta(days=random.randint(30, 500))).isoformat(),
            "last_haul_out_date": (date.today() - timedelta(days=random.randint(30, 500))).isoformat(),
            "next_inspection_date": (date.today() + timedelta(days=random.randint(7, 365))).isoformat(),
            "flag_required": True,
            "owner_type": random.choice(["Club Fleet", "Club Fleet", "Private Owner", "Leased", "Charter Fleet"]),
            "owner_name": self._person() if random.choice([False, True]) else None,
            "hourly_rate": round(random.uniform(250, 1200), 2) if cruising else round(random.uniform(80, 250), 2),
            "charter_half_day_price": round(random.uniform(800, 2500), 2) if cruising else None,
            "charter_full_day_price": round(random.uniform(1500, 5000), 2) if cruising else None,
            "currency": "SAR",
            "available_for_lessons": random.choice([True, True, False]),
            "available_for_charter": cruising and random.choice([True, True, False]),
            "located_where": random.choice(["Berth", "Mooring", "Dry Dock", "Rack Storage", "On Water", "Workshop"]),
            "status": status or random.choice(["available", "available", "available", "in_use", "chartered", "maintenance", "dry_dock", "out_of_service"]),
            "notes": random.choice(["", "New sails", "Great training boat", "Comfortable charter boat", "Needs antifouling soon", "Club favorite", "Fast racing dinghy"]),
        }

    @keyword("Generate Sailing Club Member")
    def generate_sailing_club_member(self, club=None, name=None, city=None, status=None):
        """Generates a sailing club member with level, certifications, experience, boats, membership and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``member_id``, ``member_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``nationality``, ``member_type``, ``membership_tier``, ``member_since``, ``sailing_experience_years``, ``skill_level``, ``certifications``, ``certification_expiry``, ``has_sailing_license``, ``license_number``, ``boat_class_interest``, ``owns_boat``, ``boat_name``, ``boat_berth_number``, ``preferred_sailing_area``, ``available_weekends``, ``available_weekdays``, ``can_crew``, ``can_skipper``, ``racing_interest``, ``social_events_interest``, ``volunteer_interest``, ``has_own_life_jacket``, ``life_jacket_size``, ``preferred_contact``, ``newsletter_opt_in``, ``sessions_this_season``, ``last_sailing_date``, ``fees_balance``, ``loyalty_points``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Sailing Club Member |
        """
        club = club or self.generate_sailing_club()
        name = name or self._person()
        city = city or club.get("city", random.choice(self.CITIES))
        return {
            "member_id": f"slmb_{secrets.token_hex(4)}",
            "member_number": f"SM-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(10, 75),
            "date_of_birth": (date.today() - timedelta(days=random.randint(10 * 365, 75 * 365))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"member_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.COASTAL_AREAS),
            "nationality": random.choice(["Saudi", "Saudi", "Saudi", "Egyptian", "Jordanian", "Lebanese", "British", "French", "Indian"]),
            "member_type": random.choice(["Social Member", "Sailing Member", "Family Member", "Junior Member", "Student Member", "Life Member", "Corporate Member"]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS),
            "member_since": (date.today() - timedelta(days=random.randint(30, 5000))).isoformat(),
            "sailing_experience_years": random.randint(0, 40),
            "skill_level": random.choice(["Beginner", "Beginner", "Intermediate", "Intermediate", "Advanced", "Skipper", "Instructor", "Racer"]),
            "certifications": random.sample(["RYA Day Skipper", "RYA Coastal Skipper", "RYA Competent Crew", "ASA 101", "ASA 103", "ASA 104", "VHF Radio License", "First Aid at Sea", "Powerboat Level 2", "Racing Rules"], k=random.randint(0, 4)),
            "certification_expiry": (date.today() + timedelta(days=random.randint(30, 800))).isoformat() if random.choice([False, True]) else None,
            "has_sailing_license": random.choice([True, True, False]),
            "license_number": f"SL-{random.randint(100000, 999999)}",
            "boat_class_interest": random.sample(self.BOAT_CLASSES, k=random.randint(1, 3)),
            "owns_boat": random.choice([False, False, True]),
            "boat_name": random.choice(self.BOAT_NAMES) if random.choice([False, True]) else None,
            "boat_berth_number": f"B-{random.randint(1, 250):03d}" if random.choice([False, True]) else None,
            "preferred_sailing_area": random.choice(self.COASTAL_AREAS),
            "available_weekends": random.choice([True, True, False]),
            "available_weekdays": random.choice([False, False, True]),
            "can_crew": random.choice([True, True, False]),
            "can_skipper": random.choice([True, False]),
            "racing_interest": random.choice([True, True, False]),
            "social_events_interest": random.choice([True, True, False]),
            "volunteer_interest": random.choice([False, False, True]),
            "has_own_life_jacket": random.choice([True, True, False]),
            "life_jacket_size": random.choice(["S", "M", "L", "XL", "XXL", "Kids"]),
            "preferred_contact": random.choice(["WhatsApp", "Email", "Phone", "SMS"]),
            "newsletter_opt_in": random.choice([True, True, False]),
            "sessions_this_season": random.randint(0, 50),
            "last_sailing_date": (date.today() - timedelta(days=random.randint(1, 180))).isoformat() if random.choice([False, True]) else None,
            "fees_balance": round(random.uniform(0, 2500), 2),
            "loyalty_points": random.randint(0, 3000),
            "referral_source": random.choice(["Friend", "Open Day", "Website", "Social media", "Course", "Corporate"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "lapsed", "inactive"]),
            "notes": random.choice(["", "Loves racing", "Weekend sailor", "Junior program parent", "Owns a boat", "Volunteer race committee", "Beginner looking for crew"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 2000))),
        }

    @keyword("Generate Sailing Lesson Booking")
    def generate_sailing_lesson_booking(self, club=None, member=None, boat=None, course_type=None, days_from_now=None, status=None):
        """Generates a sailing lesson booking with course, boat, instructor, schedule, weather, pricing and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``boat`` (default ``None``): Optional boat value; the default or a generated value is used when omitted.
        - ``course_type`` (default ``None``): Optional course type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``club_id``, ``club_name``, ``city``, ``member_id``, ``member_name``, ``member_phone``, ``course_type``, ``course_level``, ``boat_id``, ``boat_name``, ``boat_class``, ``instructor_name``, ``instructor_certification``, ``lesson_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``participants_count``, ``min_participants``, ``briefing_minutes``, ``topics``, ``weather_forecast``, ``weather_actual``, ``wind_speed_knots``, ``go_no_go``, ``life_jackets_provided``, ``course_material_included``, ``certificate_on_completion``, ``session_fee``, ``equipment``, ``equipment_total``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_paid``, ``booking_channel``, ``member_booking``, ``checked_in``, ``attended``, ``lessons_remaining_in_course``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Sailing Lesson Booking |
        """
        club = club or self.generate_sailing_club()
        member = member or self.generate_sailing_club_member(club)
        boat = boat or self.generate_sailing_boat(club)
        course_type = course_type or random.choice(club.get("courses", self.COURSE_TYPES))
        if course_type not in self.COURSE_TYPES:
            course_type = "Intro to Sailing"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([7, 8, 9, 10, 14, 15, 16, 17])
        duration = random.choice([120, 180, 240, 300, 360])
        participants = random.randint(1, 6)
        base = float(club.get("intro_course_price", 400))
        if "Keelboat" in course_type or "Skipper" in course_type:
            base = float(club.get("keelboat_course_price", 4500))
        elif "Dinghy" in course_type or "Junior" in course_type or "Women" in course_type:
            base = float(club.get("dinghy_course_price", 2000))
        session_fee = round(base * (duration / 240.0), 2) if duration > 240 else round(base, 2)
        equipment = []
        for desc, cost in random.sample([("Life jacket rental", 50), ("Sailing gloves", 80), ("Wetsuit rental", 120), ("Course manual", 150), ("Certificate fee", 100)], k=random.randint(0, 3)):
            equipment.append({"description": desc, "price": float(cost)})
        equipment_total = round(sum(e["price"] for e in equipment), 2)
        subtotal = round(session_fee + equipment_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"slbk_{secrets.token_hex(5)}",
            "booking_reference": f"SLB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "member_phone": member.get("phone"),
            "course_type": course_type,
            "course_level": random.choice(["Intro", "Level 1", "Level 2", "Intermediate", "Advanced", "Racing"]),
            "boat_id": boat.get("boat_id"),
            "boat_name": boat.get("name"),
            "boat_class": boat.get("boat_class"),
            "instructor_name": self._person(),
            "instructor_certification": random.choice(["RYA Instructor", "RYA Senior Instructor", "Head Coach", "ASA Instructor", "Club Instructor"]),
            "lesson_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "participants_count": participants,
            "min_participants": random.choice([2, 3, 4, 1]),
            "briefing_minutes": random.choice([15, 20, 30]),
            "topics": random.sample(["Safety briefing", "Parts of the boat", "Rigging", "Rope work", "Points of sail", "Tacking", "Gybing", "Capsize recovery", "Man overboard", "Anchoring", "Navigation", "Race starts"], k=random.randint(2, 5)),
            "weather_forecast": random.choice(self.WEATHER_CONDITIONS),
            "weather_actual": random.choice(self.WEATHER_CONDITIONS) if day <= date.today() else None,
            "wind_speed_knots": random.randint(3, 24),
            "go_no_go": random.choice(["go", "go", "go", "no_go", "pending"]) if day <= date.today() else "pending",
            "life_jackets_provided": random.choice([True, True, False]),
            "course_material_included": random.choice([True, True, False]),
            "certificate_on_completion": random.choice([True, True, False]),
            "session_fee": session_fee,
            "equipment": equipment,
            "equipment_total": equipment_total,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "SAIL10", "JUNIOR20"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Bank Transfer", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "booking_channel": random.choice(["Website", "Phone", "Walk-in", "App", "WhatsApp", "Club Office"]),
            "member_booking": random.choice([True, True, False]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "attended": random.choice([True, True, False]) if day < date.today() else None,
            "lessons_remaining_in_course": random.randint(0, 8),
            "notes": random.choice(["", "First time sailing", "Needs life jacket XL", "Bringing friend", "Junior course", "Wants racing program", "Wetsuit requested"]),
            "status": status or random.choice(self.BOOKING_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Sailing Charter Booking")
    def generate_sailing_charter_booking(self, club=None, member=None, boat=None, days_from_now=None, status=None):
        """Generates a sailing charter booking with itinerary, crew, skipper, schedule, pricing and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``boat`` (default ``None``): Optional boat value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``charter_id``, ``charter_number``, ``club_id``, ``club_name``, ``city``, ``member_id``, ``member_name``, ``member_phone``, ``charter_type``, ``boat_id``, ``boat_name``, ``boat_class``, ``charter_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_hours``, ``guests_count``, ``children_count``, ``itinerary``, ``departure_marina``, ``destination``, ``skipper_required``, ``skipper_name``, ``crew_count``, ``bareboat_charter``, ``captain_certificate_verified``, ``fuel_included``, ``life_jackets_provided``, ``safety_briefing``, ``weather_forecast``, ``weather_actual``, ``charter_fee``, ``skipper_fee``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``weather_cancellation_policy``, ``checked_in``, ``completed``, ``satisfaction_rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Sailing Charter Booking |
        """
        club = club or self.generate_sailing_club()
        member = member or self.generate_sailing_club_member(club)
        boat = boat or self.generate_sailing_boat(club, boat_class=random.choice(["Keelboat", "Catamaran", "Beneteau First 25", "Beneteau Oceanis 38", "Bavaria Cruiser", "J/80"]))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 3, 5, 7, 14, 30]))
        hour = random.choice([8, 9, 10, 11, 14])
        hours = random.choice([3, 4, 6, 8, 10])
        guests = random.randint(2, int(boat.get("max_capacity", 8) or 8))
        charter_price = float(boat.get("charter_full_day_price", club.get("charter_full_day_price", 2500)) or 2500) if hours >= 8 else float(boat.get("charter_half_day_price", club.get("charter_half_day_price", 1500)) or 1500)
        skipper_required = random.choice([True, True, False]) or not member.get("can_skipper", False)
        skipper_fee = round(random.uniform(800, 1800), 2) if skipper_required else 0.0
        extras = []
        for desc, cost in random.sample([("Catering package", 600), ("Snorkeling gear", 250), ("Fishing equipment", 400), ("Photographer", 800), ("Soft drinks and water", 200), ("BBQ lunch", 900), ("Captain/crew", 900)], k=random.randint(0, 3)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        subtotal = round(charter_price + skipper_fee + extras_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * random.choice([0.25, 0.5, 1.0]), 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "charter_id": f"slch_{secrets.token_hex(5)}",
            "charter_number": f"CH-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "member_phone": member.get("phone"),
            "charter_type": random.choice(["Half-Day Charter", "Full-Day Charter", "Sunset Cruise", "Island Trip", "Private Charter", "Corporate Charter", "Overnight Charter", "Fishing Trip"]),
            "boat_id": boat.get("boat_id"),
            "boat_name": boat.get("name"),
            "boat_class": boat.get("boat_class"),
            "charter_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(hours=hours)),
            "duration_hours": hours,
            "guests_count": guests,
            "children_count": random.randint(0, min(3, guests - 1)),
            "itinerary": random.choice(["Obhur Creek tour", "Red Sea islands trip", "Sunset cruise along Corniche", "Snorkeling at Coral Reef", "Overnight at anchorage", "Fishing at Half Moon Bay", "Jeddah Corniche sightseeing"]),
            "departure_marina": club.get("marina_name"),
            "destination": random.choice(["Obhur Creek", "Red Sea Islands", "Half Moon Bay", "Coral Reef", "Jeddah Corniche", "Overnight Anchorage"]),
            "skipper_required": skipper_required,
            "skipper_name": self._person() if skipper_required else None,
            "crew_count": random.randint(1, 3) if skipper_required else 0,
            "bareboat_charter": not skipper_required,
            "captain_certificate_verified": random.choice([True, True, False]) if not skipper_required else None,
            "fuel_included": random.choice([True, True, False]),
            "life_jackets_provided": True,
            "safety_briefing": random.choice([True, True, False]),
            "weather_forecast": random.choice(self.WEATHER_CONDITIONS),
            "weather_actual": random.choice(self.WEATHER_CONDITIONS) if day <= date.today() else None,
            "charter_fee": charter_price,
            "skipper_fee": skipper_fee,
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "CRUISE10", "MEMBER15"]),
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Bank Transfer", "Member Account"]),
            "payment_status": "paid" if deposit >= total else ("partial" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "booking_channel": random.choice(["Website", "Phone", "Walk-in", "App", "WhatsApp", "Club Office"]),
            "weather_cancellation_policy": "Free rescheduling if weather unsafe",
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "completed": random.choice([True, True, False]) if day < date.today() else None,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "status": status or random.choice(["pending", "confirmed", "confirmed", "confirmed", "checked_in", "underway", "completed", "completed", "cancelled", "weather_cancelled", "no_show"]),
            "notes": random.choice(["", "Birthday on board", "Snorkeling stop requested", "Family with children", "Corporate group", "Sunset timing", "Bring cash for fuel"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 20))),
        }

    @keyword("Generate Boat Maintenance Record")
    def generate_boat_maintenance_record(self, club=None, boat=None, maintenance_type=None, status=None):
        """Generates a boat maintenance record with tasks, parts, technician, downtime, cost and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``boat`` (default ``None``): Optional boat value; the default or a generated value is used when omitted.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``work_order_number``, ``boat_id``, ``boat_name``, ``boat_class``, ``boat_registration``, ``club_id``, ``club_name``, ``city``, ``marina``, ``maintenance_type``, ``scheduled_date``, ``started_at``, ``completed_at``, ``technician_name``, ``technician_certification``, ``tasks``, ``parts``, ``parts_total``, ``labor_hours``, ``labor_rate``, ``labor_total``, ``haul_out``, ``haul_out_fee``, ``subtotal``, ``vat``, ``total``, ``currency``, ``downtime_days``, ``issue_found``, ``issue_resolved``, ``parts_ordered``, ``parts_eta_days``, ``boat_out_of_service``, ``sea_trial_passed``, ``next_maintenance_date``, ``next_haul_out_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Boat Maintenance Record |
        """
        club = club or self.generate_sailing_club()
        boat = boat or self.generate_sailing_boat(club)
        maintenance_type = maintenance_type or random.choice(self.MAINTENANCE_TYPES)
        if maintenance_type not in self.MAINTENANCE_TYPES:
            maintenance_type = "Hull Cleaning"
        scheduled = date.today() + timedelta(days=random.choice([-30, -7, 0, 0, 1, 2, 5, 14]))
        hours = round(random.uniform(1.0, 16.0), 1)
        parts = []
        for part, qty, unit in random.sample([("Antifouling paint", 2, random.uniform(150, 450)), ("Sail repair kit", 1, random.uniform(100, 500)), ("Rigging cable", 1, random.uniform(200, 900)), ("Engine oil and filters", 1, random.uniform(150, 450)), ("Battery", 1, random.uniform(500, 1800)), ("Safety flares", 2, random.uniform(100, 350)), ("Winch grease", 1, random.uniform(50, 150)), ("Hull wax", 1, random.uniform(80, 250))], k=random.randint(0, 3)):
            parts.append({"part": part, "quantity": qty, "unit_price": round(unit, 2), "line_total": round(qty * unit, 2)})
        parts_total = round(sum(p["line_total"] for p in parts), 2)
        labor_rate = round(random.uniform(120, 400), 2)
        labor_total = round(hours * labor_rate, 2)
        haul_out = random.choice([False, False, True])
        haul_out_fee = round(random.uniform(500, 3500), 2) if haul_out else 0.0
        subtotal = round(parts_total + labor_total + haul_out_fee, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        return {
            "maintenance_id": f"slmn_{secrets.token_hex(5)}",
            "work_order_number": f"BM-{scheduled.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "boat_id": boat.get("boat_id"),
            "boat_name": boat.get("name"),
            "boat_class": boat.get("boat_class"),
            "boat_registration": boat.get("registration_number"),
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "marina": boat.get("marina", club.get("marina_name")),
            "maintenance_type": maintenance_type,
            "scheduled_date": scheduled.isoformat(),
            "started_at": self._iso(self._now() - timedelta(hours=random.randint(1, 100))),
            "completed_at": self._iso(self._now() - timedelta(hours=random.randint(0, 48))) if random.choice([False, True]) else None,
            "technician_name": self._person(),
            "technician_certification": random.choice(["Marine Mechanic", "Rigging Specialist", "Boat Builder", "Marine Electrician", "Sailmaker", "Yard Technician"]),
            "tasks": random.sample(["Pressure wash hull", "Inspect rigging", "Check through-hull fittings", "Service winches", "Check safety equipment", "Change engine oil", "Clean sails", "Check batteries", "Inspect steering", "Test navigation lights"], k=random.randint(2, 5)),
            "parts": parts,
            "parts_total": parts_total,
            "labor_hours": hours,
            "labor_rate": labor_rate,
            "labor_total": labor_total,
            "haul_out": haul_out,
            "haul_out_fee": haul_out_fee,
            "subtotal": subtotal,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "downtime_days": random.randint(0, 14),
            "issue_found": random.choice([None, None, None, "Loose rigging turnbuckle", "Worn impeller", "Corroded battery terminal", "Torn jib seam", "Cracked gelcoat", "Blocked bilge pump"]),
            "issue_resolved": random.choice([True, True, False]),
            "parts_ordered": random.choice([False, False, True]),
            "parts_eta_days": random.randint(1, 14) if random.choice([False, True]) else None,
            "boat_out_of_service": random.choice([False, False, True]),
            "sea_trial_passed": random.choice([True, True, True, False]),
            "next_maintenance_date": (scheduled + timedelta(days=random.choice([30, 90, 180, 365]))).isoformat(),
            "next_haul_out_date": (scheduled + timedelta(days=random.choice([180, 365]))).isoformat() if haul_out else None,
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "waiting_parts", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Boat back in water", "Ready for charter season", "New antifouling applied", "Sea trial passed", "Waiting for sail repair", "Rigging tuned"]),
        }

    @keyword("Generate Sailing Club Membership")
    def generate_sailing_club_membership(self, club=None, member=None, tier=None, status=None):
        """Generates a sailing club membership with tier, price, sailing privileges, usage, dates and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``city``, ``member_id``, ``member_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``sailing_privileges``, ``boat_hire_discount_percent``, ``course_discount_percent``, ``free_sailing_sessions``, ``free_sessions_used``, ``crew_placement_priority``, ``race_entry_included``, ``social_events_included``, ``family_members_count``, ``junior_member_included``, ``clubhouse_access``, ``guest_passes``, ``life_jacket_included``, ``sailing_license_assistance``, ``boat_inspection_included``, ``berth_discount_percent``, ``volunteer_credits``, ``payment_method``, ``payment_status``, ``loyalty_points``, ``total_saved``, ``status``, ``notes``, ``created_at``, ``Social``, ``Sailing``, ``Crew``, ``Skipper``, ``Family``, ``Junior``, ``Student``, ``Corporate``, ``Life Member``.

        Example:
        | ${result}= | Generate Sailing Club Membership |
        """
        club = club or self.generate_sailing_club()
        member = member or self.generate_sailing_club_member(club)
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Sailing"
        price_map = {"Social": 600, "Sailing": 1800, "Crew": 1200, "Skipper": 2500, "Family": 3200, "Junior": 500, "Student": 700, "Corporate": 12000, "Life Member": 0}
        price = round(float(price_map.get(tier, 1800)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 200))
        end = start + timedelta(days=random.choice([90, 180, 365]))
        return {
            "membership_id": f"slms_{secrets.token_hex(5)}",
            "membership_number": f"SLM-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "phone": member.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Annual", "Annual", "Quarterly", "Monthly"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "sailing_privileges": tier not in ("Social",),
            "boat_hire_discount_percent": {"Social": 0, "Sailing": 10, "Crew": 5, "Skipper": 15, "Family": 15, "Junior": 5, "Student": 10, "Corporate": 20, "Life Member": 25}.get(tier, 10),
            "course_discount_percent": {"Social": 0, "Sailing": 10, "Crew": 5, "Skipper": 15, "Family": 10, "Junior": 20, "Student": 20, "Corporate": 15, "Life Member": 25}.get(tier, 10),
            "free_sailing_sessions": {"Social": 0, "Sailing": 2, "Crew": 1, "Skipper": 4, "Family": 4, "Junior": 2, "Student": 2, "Corporate": 6, "Life Member": 999}.get(tier, 2),
            "free_sessions_used": random.randint(0, 3),
            "crew_placement_priority": tier in ("Sailing", "Skipper", "Family", "Life Member"),
            "race_entry_included": tier in ("Skipper", "Family", "Life Member") or random.choice([False, True]),
            "social_events_included": tier not in ("Junior", "Student") and random.choice([True, True, False]),
            "family_members_count": random.randint(2, 5) if tier == "Family" else 1,
            "junior_member_included": tier == "Family" or random.choice([False, False, True]),
            "clubhouse_access": True,
            "guest_passes": random.randint(0, 4),
            "life_jacket_included": random.choice([False, True]),
            "sailing_license_assistance": random.choice([False, True]),
            "boat_inspection_included": random.choice([False, False, True]),
            "berth_discount_percent": random.choice([0, 5, 10, 15]),
            "volunteer_credits": random.randint(0, 10),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 2500), 2),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Racing crew", "Family membership", "Weekend sailor", "Skipper member", "Junior program parent", "Loves island charters"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 250))),
        }

    @keyword("Generate Sailing Club Invoice")
    def generate_sailing_club_invoice(self, club=None, member=None, booking=None, discount_percent=None, status=None):
        """Generates a sailing club invoice with course, charter, membership or maintenance lines, VAT and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``city``, ``member_id``, ``member_name``, ``member_phone``, ``booking_id``, ``booking_reference``, ``invoice_date``, ``due_date``, ``service_date``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``promo_code``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_applied``, ``member_discount_applied``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Sailing Club Invoice |
        """
        club = club or self.generate_sailing_club()
        member = member or self.generate_sailing_club_member(club)
        booking = booking or self.generate_sailing_lesson_booking(club=club, member=member)
        lines = []
        if "booking_id" in booking and booking.get("booking_id", "").startswith("slch"):
            lines.append({"description": f"{booking.get('charter_type', 'Sailing Charter')} - {booking.get('boat_name')} ({booking.get('charter_date')})", "quantity": 1, "unit_price": float(booking.get("charter_fee", 0)), "line_total": round(float(booking.get("charter_fee", 0)), 2)})
            if float(booking.get("skipper_fee", 0) or 0) > 0:
                lines.append({"description": f"Skipper fee - {booking.get('skipper_name')}", "quantity": 1, "unit_price": float(booking.get("skipper_fee", 0)), "line_total": round(float(booking.get("skipper_fee", 0)), 2)})
        else:
            lines.append({"description": f"{booking.get('course_type', 'Sailing Lesson')} - {booking.get('lesson_date', date.today().isoformat())}", "quantity": 1, "unit_price": float(booking.get("session_fee", 0)), "line_total": round(float(booking.get("session_fee", 0)), 2)})
        for extra in booking.get("equipment", []) or booking.get("extras", []) or []:
            desc = extra.get("description", "Extra")
            price = float(extra.get("price", 0))
            lines.append({"description": desc, "quantity": 1, "unit_price": price, "line_total": price})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0, 15.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"slinv_{secrets.token_hex(5)}",
            "invoice_number": f"SLI-{today.year}-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "member_phone": member.get("phone"),
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference") or booking.get("charter_number"),
            "invoice_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 15, 30]))).isoformat(),
            "service_date": booking.get("lesson_date") or booking.get("charter_date"),
            "lines": lines,
            "lines_count": len(lines),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "promo_code": booking.get("promo_code"),
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Bank Transfer", "Member Account"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "deposit_applied": float(booking.get("deposit_paid", 0) or 0),
            "member_discount_applied": random.choice([False, False, True]),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Thank you for sailing with us", "Weather cancellation credit applied", "Member discount applied", "Balance due before charter", "Payment received"]),
        }
