import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class HotAirBalloonDataGenerator:
    """
    Robot Framework library for hot-air-balloon test data: operators, balloons,
    pilots, passengers, flight bookings, flight logs, maintenance records and
    memberships.

    Examples:
    | ${operator}= | Generate Balloon Operator | city=AlUla |
    | ${balloon}= | Generate Hot Air Balloon | operator=${operator} |
    | ${booking}= | Generate Balloon Flight Booking | operator=${operator} | balloon=${balloon} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FLIGHT_TYPES = ["Sunrise Flight", "Sunset Flight", "Standard Flight", "Private Flight", "Champagne Flight", "Photography Flight", "VIP Flight", "Group Flight", "Discovery Flight", "Multi-Day Package", "Desert Savannah Flight", "Heritage Flight"]
    BALLOON_SIZES = ["Small 4-6 pax", "Standard 8-12 pax", "Medium 12-16 pax", "Large 16-24 pax", "Mega 24-32 pax", "VIP 2-4 pax", "Private 2 pax"]
    MANUFACTURERS = ["Cameron Balloons", "Lindstrand", "Ultramagic", "Kubicek", "Balloon Factory", "Aerostar", "Avian Balloon"]
    ENVELOPE_MODELS = ["Cameron Z-Series", "Lindstrand LBL", "Ultramagic N-Series", "Kubicek BB-Series", "Aerostar", "Rainbow Series", "Special Shape"]
    FLIGHT_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "briefing", "inflating", "airborne", "landed", "completed", "cancelled", "weather_cancelled", "no_show"]
    LICENSE_TYPES = ["Private Pilot", "Commercial Balloon Pilot", "Flight Instructor", "Check Airman", "Student Pilot"]
    WEATHER_CONDITIONS = ["Clear", "Light Wind", "Calm", "Partly Cloudy", "Hazy", "Hot", "Cool", "Gusty", "Sandstorm Risk"]
    CITIES = ["AlUla", "Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "Tabuk"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    OPERATOR_NAMES = ["Sky Nomads Ballooning", "AlUla Balloon Adventures", "Desert Breeze Balloons", "Royal Balloon Flights", "Sunrise Balloons", "Red Sands Ballooning", "Cloud Nine Balloons", "Oasis Balloon Company"]
    BALLOON_NAMES = ["Desert Princess", "Golden Sunrise", "Ruby Falcon", "Blue Oasis", "Wind Whisper", "Sahara Dream", "Crimson Cloud", "Silver Moon", "Star Dancer", "Heritage One", "Sun Chaser", "Falcon Spirit"]
    REGISTRATIONS = ["HZ-BAA", "HZ-BAB", "HZ-BAC", "HZ-BAD", "HZ-BAE", "HZ-BAF", "HZ-BAG", "HZ-BAH", "HZ-BAI", "HZ-BAJ"]
    ENVELOPE_SCHEMES = ["Saudi Green", "Desert Sunset", "Royal Blue & Gold", "Rainbow", "Red & White", "AlUla Heritage", "Arabic Patterns", "Sky Blue", "White Pearl"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(HotAirBalloonDataGenerator.FIRST_NAMES)} {random.choice(HotAirBalloonDataGenerator.LAST_NAMES)}"

    @keyword("Get Hot Air Balloon Flight Types")
    def get_hot_air_balloon_flight_types(self):
        """Returns supported hot air balloon flight types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Hot Air Balloon Flight Types |
        """
        return list(self.FLIGHT_TYPES)

    @keyword("Get Hot Air Balloon Pilot Licenses")
    def get_hot_air_balloon_pilot_licenses(self):
        """Returns supported hot air balloon pilot license types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Hot Air Balloon Pilot Licenses |
        """
        return list(self.LICENSE_TYPES)

    @keyword("Generate Balloon Operator")
    def generate_balloon_operator(self, name=None, city=None, status=None):
        """Generates a balloon operator with fleet, pilots, launch sites, flights, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``operator_id``, ``operator_code``, ``name``, ``owner_name``, ``operations_manager``, ``chief_pilot``, ``city``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``founded_year``, ``license_number``, ``license_expiry``, ``balloons_count``, ``balloon_sizes``, ``pilots_count``, ``crew_count``, ``launch_sites``, ``flight_types``, ``sunrise_flights``, ``sunset_flights``, ``private_flights``, ``champagne_flight``, ``photography_flight``, ``vip_experience``, ``hotel_pickup``, ``breakfast_included``, ``flight_duration_minutes``, ``standard_flight_price``, ``private_flight_price``, ``champagne_flight_price``, ``photography_flight_price``, ``vip_flight_price``, ``currency``, ``max_wind_knots``, ``min_visibility_km``, ``min_age``, ``min_height_cm``, ``max_weight_kg``, ``pregnant_women_allowed``, ``weather_dependent``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``cafe``, ``gift_shop``, ``chase_vehicle``, ``flight_certificate``, ``languages``, ``safety_record``, ``rating``, ``reviews_count``, ``operating_months``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Balloon Operator |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.OPERATOR_NAMES)} {city}"
        fleet = random.randint(1, 20)
        return {
            "operator_id": f"blop_{secrets.token_hex(4)}",
            "operator_code": f"BO-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "operations_manager": self._person(),
            "chief_pilot": self._person(),
            "city": city,
            "address": f"{random.choice(['Airport Road', 'Desert Road', 'King Fahd Road', 'Heritage Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"fly_{secrets.token_hex(3)}@balloon.example.sa",
            "website": f"https://www.balloon_{secrets.token_hex(2)}.example.sa",
            "founded_year": random.randint(2008, 2024),
            "license_number": f"GACA-BO-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(60, 1000))).isoformat(),
            "balloons_count": fleet,
            "balloon_sizes": random.sample(self.BALLOON_SIZES, k=random.randint(2, 5)),
            "pilots_count": random.randint(2, 30),
            "crew_count": random.randint(4, 40),
            "launch_sites": random.sample(["AlUla Old Town", "Madain Saleh", "Elephant Rock", "Sharaan Reserve", "Al Gharameel", "Hegra", "Desert Camp", "Heritage Oasis"], k=random.randint(1, 4)),
            "flight_types": random.sample(self.FLIGHT_TYPES, k=random.randint(4, 9)),
            "sunrise_flights": random.choice([True, True, False]),
            "sunset_flights": random.choice([True, True, False]),
            "private_flights": random.choice([True, True, False]),
            "champagne_flight": random.choice([True, True, False]),
            "photography_flight": random.choice([True, True, False]),
            "vip_experience": random.choice([True, True, False]),
            "hotel_pickup": random.choice([True, True, False]),
            "breakfast_included": random.choice([True, True, False]),
            "flight_duration_minutes": random.choice([45, 60, 75, 90, 120]),
            "standard_flight_price": round(random.uniform(900, 2200), 2),
            "private_flight_price": round(random.uniform(4500, 12000), 2),
            "champagne_flight_price": round(random.uniform(1400, 3000), 2),
            "photography_flight_price": round(random.uniform(1800, 4000), 2),
            "vip_flight_price": round(random.uniform(2500, 6000), 2),
            "currency": "SAR",
            "max_wind_knots": random.choice([8, 10, 12, 15]),
            "min_visibility_km": random.choice([3, 5, 8, 10]),
            "min_age": random.choice([4, 5, 6, 8]),
            "min_height_cm": random.choice([100, 110, 120, 130]),
            "max_weight_kg": random.choice([110, 120, 130, 140]),
            "pregnant_women_allowed": False,
            "weather_dependent": True,
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([False, True]),
            "card_accepted": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "gift_shop": random.choice([True, True, False]),
            "chase_vehicle": random.choice([True, True, True, False]),
            "flight_certificate": True,
            "languages": random.sample(["Arabic", "English", "French"], k=random.randint(1, 3)),
            "safety_record": random.choice(["Excellent", "Excellent", "Very Good", "Good"]),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "reviews_count": random.randint(20, 4000),
            "operating_months": random.choice(["September - April", "October - March", "Year-round", "September - May"]),
            "status": status or random.choice(["active", "active", "active", "active", "busy", "seasonal", "weather_hold", "inactive"]),
            "notes": random.choice(["", "Sunrise flights over AlUla", "Champagne breakfast included", "Photography specialists", "Large balloon fleet", "VIP private flights", "Hotel pickup available"]),
        }

    @keyword("Generate Hot Air Balloon")
    def generate_hot_air_balloon(self, operator=None, size=None, status=None):
        """Generates a hot air balloon with envelope, basket, burner, equipment, certification and status.

        Arguments:
        - ``operator`` (default ``None``): Optional operator value; the default or a generated value is used when omitted.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``balloon_id``, ``balloon_code``, ``registration``, ``name``, ``operator_id``, ``operator_name``, ``city``, ``size_category``, ``passenger_capacity``, ``envelope_manufacturer``, ``envelope_model``, ``envelope_serial``, ``envelope_volume_m3``, ``envelope_weight_kg``, ``envelope_hours``, ``envelope_color_scheme``, ``envelope_condition``, ``basket_manufacturer``, ``basket_serial``, ``basket_material``, ``basket_condition``, ``burner_manufacturer``, ``burner_model``, ``burner_hours``, ``burner_condition``, ``fuel_tanks_count``, ``fuel_capacity_liters``, ``max_fuel_liters``, ``instruments``, ``flight_manual_onboard``, ``fire_extinguisher``, ``first_aid_kit``, ``life_jackets``, ``champagne_tables``, ``camera_mount``, ``doors``, ``max_wind_knots``, ``max_passenger_weight_kg``, ``empty_weight_kg``, ``max_gross_weight_kg``, ``registration_expiry``, ``certificate_of_airworthiness``, ``insurance_expiry``, ``last_annual_inspection``, ``next_annual_inspection``, ``last_flight_date``, ``total_flights``, ``assigned_pilot``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hot Air Balloon |
        """
        operator = operator or self.generate_balloon_operator()
        size = size or random.choice(operator.get("balloon_sizes", self.BALLOON_SIZES))
        if size not in self.BALLOON_SIZES:
            size = "Standard 8-12 pax"
        registration = random.choice(self.REGISTRATIONS) + f"{random.randint(1, 9)}"
        return {
            "balloon_id": f"blhn_{secrets.token_hex(4)}",
            "balloon_code": registration,
            "registration": registration,
            "name": random.choice(self.BALLOON_NAMES),
            "operator_id": operator.get("operator_id"),
            "operator_name": operator.get("name"),
            "city": operator.get("city"),
            "size_category": size,
            "passenger_capacity": random.choice([2, 4, 6, 8, 10, 12, 16, 20, 24, 28, 32]),
            "envelope_manufacturer": random.choice(self.MANUFACTURERS),
            "envelope_model": random.choice(self.ENVELOPE_MODELS),
            "envelope_serial": f"ENV-{secrets.token_hex(4).upper()}",
            "envelope_volume_m3": random.choice([2100, 2800, 3400, 4200, 5000, 6000, 7700, 10500]),
            "envelope_weight_kg": round(random.uniform(120, 350), 1),
            "envelope_hours": round(random.uniform(100, 3500), 1),
            "envelope_color_scheme": random.choice(self.ENVELOPE_SCHEMES),
            "envelope_condition": random.choice(["excellent", "good", "good", "fair", "needs_inspection"]),
            "basket_manufacturer": random.choice(["Cameron", "Lindstrand", "Ultramagic", "Kubicek", "Aerostar"]),
            "basket_serial": f"BAS-{secrets.token_hex(4).upper()}",
            "basket_material": random.choice(["Wicker", "Composite", "Aluminum", "Wicker with composite frame"]),
            "basket_condition": random.choice(["excellent", "good", "good", "fair"]),
            "burner_manufacturer": random.choice(["Cameron", "Lindstrand", "Ultramagic", "Kubicek", "Aerostar"]),
            "burner_model": random.choice(["Double burner", "Quad burner", "Single burner", "High-power burner"]),
            "burner_hours": round(random.uniform(50, 2000), 1),
            "burner_condition": random.choice(["excellent", "good", "good", "needs_service"]),
            "fuel_tanks_count": random.choice([2, 2, 4, 4, 6]),
            "fuel_capacity_liters": random.choice([80, 120, 160, 200, 240]),
            "max_fuel_liters": random.choice([160, 200, 240, 300, 360]),
            "instruments": random.sample(["Altimeter", "Variometer", "GPS", "VHF Radio", "Transponder", "Temperature gauge", "Compass", "Wind indicator"], k=random.randint(4, 7)),
            "flight_manual_onboard": True,
            "fire_extinguisher": random.choice([True, True, False]),
            "first_aid_kit": True,
            "life_jackets": random.choice([False, False, True]),
            "champagne_tables": random.choice([False, False, True]),
            "camera_mount": random.choice([False, False, True]),
            "doors": random.choice(["Open", "Quick-release door", "Removable panel"]),
            "max_wind_knots": random.choice([8, 10, 12, 15]),
            "max_passenger_weight_kg": random.choice([110, 120, 130, 140]),
            "empty_weight_kg": round(random.uniform(280, 650), 1),
            "max_gross_weight_kg": random.choice([1500, 1800, 2200, 2800, 3400, 4200]),
            "registration_expiry": (date.today() + timedelta(days=random.randint(30, 800))).isoformat(),
            "certificate_of_airworthiness": (date.today() + timedelta(days=random.randint(30, 800))).isoformat(),
            "insurance_expiry": (date.today() + timedelta(days=random.randint(30, 800))).isoformat(),
            "last_annual_inspection": (date.today() - timedelta(days=random.randint(10, 300))).isoformat(),
            "next_annual_inspection": (date.today() + timedelta(days=random.randint(10, 300))).isoformat(),
            "last_flight_date": (date.today() - timedelta(days=random.randint(1, 60))).isoformat(),
            "total_flights": random.randint(50, 5000),
            "assigned_pilot": self._person() if random.choice([False, True]) else None,
            "status": status or random.choice(["available", "available", "available", "in_use", "inflating", "maintenance", "inspection_due", "grounded", "retired"]),
            "notes": random.choice(["", "Flagship balloon", "Large group favorite", "VIP private balloon", "Special shape", "New burner", "Recently inspected", "Camera mount"]),
        }

    @keyword("Generate Balloon Pilot")
    def generate_balloon_pilot(self, operator=None, name=None, status=None):
        """Generates a balloon pilot with license, ratings, flight hours, experience, schedule and status.

        Arguments:
        - ``operator`` (default ``None``): Optional operator value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``pilot_id``, ``pilot_code``, ``name``, ``gender``, ``age``, ``operator_id``, ``operator_name``, ``city``, ``phone``, ``email``, ``license_type``, ``license_number``, ``license_expiry``, ``ratings``, ``medical_class``, ``medical_expiry``, ``total_flight_hours``, ``flights_count``, ``passengers_carried``, ``years_experience``, ``favorite_flight_type``, ``preferred_flight_time``, ``launch_sites_experience``, ``languages``, ``emergency_landings``, ``safety_incidents``, ``first_aid_certified``, ``radio_license``, ``availability``, ``work_days``, ``shift``, ``hourly_rate``, ``flight_pay``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Balloon Pilot |
        """
        operator = operator or self.generate_balloon_operator()
        name = name or self._person()
        hours = round(random.uniform(150, 6000), 1)
        return {
            "pilot_id": f"blpl_{secrets.token_hex(4)}",
            "pilot_code": f"BP-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(22, 65),
            "operator_id": operator.get("operator_id"),
            "operator_name": operator.get("name"),
            "city": operator.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"pilot_{secrets.token_hex(3)}@balloon.example.sa",
            "license_type": random.choice(self.LICENSE_TYPES),
            "license_number": f"GACA-BP-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 800))).isoformat(),
            "ratings": random.sample(["Tandem/Special Shape", "Night Flight", "Commercial", "Flight Instructor", "Mountain Flying", "Champagne Flight", "Multi-Balloon Operations"], k=random.randint(1, 3)),
            "medical_class": random.choice(["Class 1", "Class 2", "Class 1"]),
            "medical_expiry": (date.today() + timedelta(days=random.randint(30, 400))).isoformat(),
            "total_flight_hours": hours,
            "flights_count": random.randint(100, 3000),
            "passengers_carried": random.randint(500, 30000),
            "years_experience": random.randint(1, 30),
            "favorite_flight_type": random.choice(self.FLIGHT_TYPES),
            "preferred_flight_time": random.choice(["Sunrise", "Sunset", "Morning", "Evening"]),
            "launch_sites_experience": random.sample(["AlUla", "Madain Saleh", "Elephant Rock", "Sharaan", "Hegra"], k=random.randint(1, 3)),
            "languages": random.sample(["Arabic", "English", "French"], k=random.randint(1, 3)),
            "emergency_landings": random.randint(0, 5),
            "safety_incidents": random.randint(0, 1),
            "first_aid_certified": random.choice([True, True, False]),
            "radio_license": random.choice([True, True, True, False]),
            "availability": random.choice(["available", "available", "flying", "on_leave", "weather_hold"]),
            "work_days": random.sample(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], k=random.randint(4, 7)),
            "shift": random.choice(["Sunrise", "Sunset", "Both", "Flexible"]),
            "hourly_rate": round(random.uniform(100, 300), 2),
            "flight_pay": round(random.uniform(150, 600), 2),
            "rating": round(random.uniform(4.3, 5.0), 1),
            "reviews_count": random.randint(0, 800),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "flying", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Great storyteller", "Smooth landings", "Sunrise specialist", "Speaks English and Arabic", "Veteran pilot", "Champagne flight expert", "Safety-focused"]),
        }

    @keyword("Generate Balloon Passenger")
    def generate_balloon_passenger(self, name=None, city=None, status=None):
        """Generates a balloon passenger with preferences, group, health info, history, contacts and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``passenger_id``, ``passenger_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``nationality``, ``guardian_name``, ``guardian_phone``, ``weight_kg``, ``height_cm``, ``fear_of_heights``, ``first_flight``, ``prefers_sunrise``, ``prefers_sunset``, ``prefers_private_flight``, ``celebrating``, ``dietary_restrictions``, ``medical_conditions``, ``mobility_assistance``, ``photo_package``, ``champagne_package``, ``video_package``, ``breakfast_requested``, ``hotel_pickup``, ``hotel_name``, ``group_size``, ``group_type``, ``preferred_language``, ``visits_count``, ``has_voucher``, ``voucher_number``, ``favorite_site``, ``preferred_contact``, ``birthday``, ``emergency_contact``, ``emergency_phone``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Balloon Passenger |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        age = random.randint(5, 80)
        return {
            "passenger_id": f"blpg_{secrets.token_hex(4)}",
            "passenger_number": f"BAL-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"passenger_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "nationality": random.choice(["Saudi", "Saudi", "Saudi", "Egyptian", "Jordanian", "American", "British", "French", "Indian"]),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "weight_kg": random.randint(20, 130),
            "height_cm": random.randint(100, 200),
            "fear_of_heights": random.choice(["None", "Mild", "Moderate", "High"]),
            "first_flight": random.choice([True, True, False]),
            "prefers_sunrise": random.choice([True, True, False]),
            "prefers_sunset": random.choice([False, False, True]),
            "prefers_private_flight": random.choice([False, False, True]),
            "celebrating": random.choice([None, None, "Birthday", "Anniversary", "Proposal", "Honeymoon", "Graduation", "Retirement"]),
            "dietary_restrictions": random.sample(["None", "None", "Vegetarian", "Vegan", "Gluten-free", "Halal", "Nut allergy", "Diabetic"], k=random.randint(1, 2)),
            "medical_conditions": random.sample(["None", "None", "None", "Heart condition", "Pregnancy", "Recent surgery", "Back/neck injury", "Epilepsy", "Mobility issues"], k=random.randint(1, 2)),
            "mobility_assistance": random.choice([False, False, False, True]),
            "photo_package": random.choice([False, True]),
            "champagne_package": random.choice([False, False, True]),
            "video_package": random.choice([False, False, True]),
            "breakfast_requested": random.choice([False, True]),
            "hotel_pickup": random.choice([False, True]),
            "hotel_name": random.choice([None, None, "Shaden Resort", "Habitas AlUla", "Banyan Tree AlUla", "Sahary AlUla"]) if random.choice([False, True]) else None,
            "group_size": random.randint(1, 12),
            "group_type": random.choice(["Solo", "Couple", "Friends", "Family", "Corporate", "Influencer"]),
            "preferred_language": random.choice(["Arabic", "English", "French"]),
            "visits_count": random.randint(0, 5),
            "has_voucher": random.choice([False, False, True]),
            "voucher_number": f"GV-{random.randint(100000, 999999)}" if random.choice([False, True]) else None,
            "favorite_site": random.choice(["AlUla Old Town", "Elephant Rock", "Sharaan Reserve", "Hegra", "Madain Saleh"]),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "referral_source": random.choice(["Hotel", "Website", "Instagram", "Gift voucher", "Travel agency", "Friend"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "First balloon flight", "Proposal flight", "Photography enthusiast", "Family with kids", "VIP guest", "Gift voucher", "Nervous flyer"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
        }

    @keyword("Generate Balloon Flight Booking")
    def generate_balloon_flight_booking(self, operator=None, balloon=None, passenger=None, flight_type=None, days_from_now=None, status=None):
        """Generates a balloon flight booking with schedule, launch site, pilot, weather, pricing and status.

        Arguments:
        - ``operator`` (default ``None``): Optional operator value; the default or a generated value is used when omitted.
        - ``balloon`` (default ``None``): Optional balloon value; the default or a generated value is used when omitted.
        - ``passenger`` (default ``None``): Optional passenger value; the default or a generated value is used when omitted.
        - ``flight_type`` (default ``None``): Optional flight type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``operator_id``, ``operator_name``, ``city``, ``balloon_id``, ``balloon_name``, ``balloon_registration``, ``passenger_id``, ``passenger_name``, ``passenger_phone``, ``pilot_name``, ``flight_type``, ``flight_date``, ``meeting_time``, ``start_time``, ``start_at``, ``flight_duration_minutes``, ``total_experience_minutes``, ``guests_count``, ``private_basket``, ``launch_site``, ``launch_field``, ``chase_vehicle``, ``hotel_pickup``, ``pickup_time``, ``breakfast_included``, ``champagne_included``, ``celebration``, ``weather_forecast``, ``wind_speed_knots``, ``temperature_c``, ``weather_status``, ``waiver_signed``, ``medical_declaration_signed``, ``weight_verified``, ``training_completed``, ``flight_price``, ``guests_price``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``rescheduled``, ``reschedule_reason``, ``checked_in``, ``flew``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Balloon Flight Booking |
        """
        operator = operator or self.generate_balloon_operator()
        balloon = balloon or self.generate_hot_air_balloon(operator)
        passenger = passenger or self.generate_balloon_passenger(city=operator.get("city"))
        flight_type = flight_type or random.choice(operator.get("flight_types", self.FLIGHT_TYPES))
        if flight_type not in self.FLIGHT_TYPES:
            flight_type = "Sunrise Flight"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        sunrise = "Sunrise" in flight_type or random.choice([False, True])
        hour = random.choice([5, 5, 6, 6, 7]) if sunrise else random.choice([16, 16, 17, 17, 18])
        guests = random.randint(1, min(8, int(balloon.get("passenger_capacity", 8) or 8)))
        price_map = {"Sunrise Flight": operator.get("standard_flight_price", 1400), "Sunset Flight": operator.get("standard_flight_price", 1400), "Standard Flight": operator.get("standard_flight_price", 1400), "Private Flight": operator.get("private_flight_price", 7000), "Champagne Flight": operator.get("champagne_flight_price", 2200), "Photography Flight": operator.get("photography_flight_price", 2600), "VIP Flight": operator.get("vip_flight_price", 3800), "Group Flight": operator.get("standard_flight_price", 1400) * 0.9, "Discovery Flight": operator.get("standard_flight_price", 1400) * 0.85}
        base = float(price_map.get(flight_type, operator.get("standard_flight_price", 1400)))
        private = "Private" in flight_type
        subtotal = round(base * (1 if private else guests), 2)
        extras = []
        for desc, cost in random.sample([("Champagne celebration", 350), ("Photography package", 500), ("Breakfast", 200), ("Hotel pickup", 250), ("Video package", 450), ("Souvenir certificate frame", 80), ("Private basket upgrade", 1200)], k=random.randint(0, 3)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        subtotal = round(subtotal + extras_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"blbk_{secrets.token_hex(5)}",
            "booking_reference": f"BF-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "operator_id": operator.get("operator_id"),
            "operator_name": operator.get("name"),
            "city": operator.get("city"),
            "balloon_id": balloon.get("balloon_id"),
            "balloon_name": balloon.get("name"),
            "balloon_registration": balloon.get("registration"),
            "passenger_id": passenger.get("passenger_id"),
            "passenger_name": passenger.get("name"),
            "passenger_phone": passenger.get("phone"),
            "pilot_name": self._person(),
            "flight_type": flight_type,
            "flight_date": day.isoformat(),
            "meeting_time": f"{hour - 1:02d}:00",
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "flight_duration_minutes": int(operator.get("flight_duration_minutes", 60) or 60),
            "total_experience_minutes": random.choice([180, 210, 240]),
            "guests_count": guests,
            "private_basket": private,
            "launch_site": random.choice(operator.get("launch_sites", ["AlUla Old Town", "Elephant Rock", "Sharan", "Hegra"])),
            "launch_field": random.choice(["Launch Site A", "Launch Site B", "Desert Camp", "Oasis Field", "Heritage Site"]),
            "chase_vehicle": random.choice([True, True, False]),
            "hotel_pickup": any("Hotel" in e["description"] for e in extras) or random.choice([False, True]),
            "pickup_time": f"{hour - 2:02d}:00" if random.choice([False, True]) else None,
            "breakfast_included": bool(operator.get("breakfast_included", False)) or random.choice([False, True]),
            "champagne_included": bool(operator.get("champagne_flight", False)) and "Champagne" in flight_type or any("Champagne" in e["description"] for e in extras),
            "celebration": passenger.get("celebrating"),
            "weather_forecast": random.choice(self.WEATHER_CONDITIONS),
            "wind_speed_knots": random.randint(0, 15),
            "temperature_c": round(random.uniform(12, 30), 1),
            "weather_status": random.choice(["GO", "GO", "GO", "HOLD", "NO_GO"]),
            "waiver_signed": random.choice([True, True, True, False]),
            "medical_declaration_signed": random.choice([True, True, True, False]),
            "weight_verified": random.choice([True, True, True, False]),
            "training_completed": random.choice([True, True, False]),
            "flight_price": base,
            "guests_price": subtotal - extras_total,
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "SKY10", "SUNRISE15"]),
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Bank Transfer", "STC Pay"]),
            "payment_status": "paid" if deposit >= total else ("partial" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "booking_channel": random.choice(["Website", "Phone", "App", "Hotel Concierge", "Travel Agency", "Gift Voucher"]),
            "rescheduled": random.choice([False, False, False, True]),
            "reschedule_reason": random.choice([None, None, None, "Weather", "Wind", "Balloon maintenance", "Customer request"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "flew": random.choice([True, True, False]) if day < date.today() else None,
            "satisfaction_rating": random.choice([None, None, 5, 5, 5, 4]) if day < date.today() else None,
            "notes": random.choice(["", "Sunrise flight", "Proposal on board", "First balloon flight", "VIP private flight", "Photography request", "Family group", "Champagne breakfast"]),
            "status": status or ("completed" if day < date.today() else random.choice(["pending", "confirmed", "confirmed", "confirmed", "checked_in", "completed", "cancelled", "weather_cancelled", "no_show"])),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Balloon Flight Log")
    def generate_balloon_flight_log(self, booking=None, balloon=None, pilot=None, status=None):
        """Generates a balloon flight log with launch/landing, altitude, duration, passengers and status.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``balloon`` (default ``None``): Optional balloon value; the default or a generated value is used when omitted.
        - ``pilot`` (default ``None``): Optional pilot value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``flight_log_id``, ``flight_number``, ``booking_id``, ``booking_reference``, ``operator_name``, ``city``, ``balloon_id``, ``balloon_name``, ``balloon_registration``, ``pilot_id``, ``pilot_name``, ``flight_date``, ``takeoff_time``, ``landing_time``, ``takeoff_at``, ``landing_at``, ``flight_duration_minutes``, ``launch_site``, ``launch_coordinates``, ``landing_site``, ``landing_distance_km``, ``max_altitude_ft``, ``max_altitude_m``, ``average_speed_kmh``, ``max_climb_rate_ms``, ``max_descent_rate_ms``, ``wind_speed_knots``, ``wind_direction``, ``temperature_c``, ``visibility_km``, ``passengers_count``, ``passenger_weight_kg``, ``fuel_used_liters``, ``burner_hours_added``, ``inflations_count``, ``basket_landing``, ``chase_vehicle_arrival_minutes``, ``champagne_toast``, ``flight_certificates_given``, ``photos_taken``, ``video_recorded``, ``incidents``, ``pilot_notes``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Balloon Flight Log |
        """
        booking = booking or self.generate_balloon_flight_booking()
        balloon = balloon or {"balloon_id": booking.get("balloon_id"), "registration": booking.get("balloon_registration"), "name": booking.get("balloon_name")}
        pilot = pilot or {"pilot_id": f"blpl_{secrets.token_hex(3)}", "name": booking.get("pilot_name")}
        duration = int(booking.get("flight_duration_minutes", 60) or 60)
        takeoff = self._now() - timedelta(days=random.randint(0, 20), hours=random.randint(1, 4))
        landing = takeoff + timedelta(minutes=duration + random.randint(-10, 20))
        return {
            "flight_log_id": f"bllg_{secrets.token_hex(5)}",
            "flight_number": f"FL-{random.randint(100000, 999999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "operator_name": booking.get("operator_name"),
            "city": booking.get("city"),
            "balloon_id": balloon.get("balloon_id"),
            "balloon_name": balloon.get("name"),
            "balloon_registration": balloon.get("registration"),
            "pilot_id": pilot.get("pilot_id"),
            "pilot_name": pilot.get("name"),
            "flight_date": takeoff.date().isoformat(),
            "takeoff_time": takeoff.strftime("%H:%M"),
            "landing_time": landing.strftime("%H:%M"),
            "takeoff_at": self._iso(takeoff),
            "landing_at": self._iso(landing),
            "flight_duration_minutes": int((landing - takeoff).total_seconds() // 60),
            "launch_site": booking.get("launch_site"),
            "launch_coordinates": f"{round(random.uniform(24, 31), 5)}, {round(random.uniform(37, 46), 5)}",
            "landing_site": random.choice(["Desert plain", "Farmland", "Oasis edge", "Rocky plateau", "Designated landing zone"]),
            "landing_distance_km": round(random.uniform(2, 18), 1),
            "max_altitude_ft": random.choice([2000, 2500, 3000, 3500, 4000, 5000]),
            "max_altitude_m": random.choice([600, 750, 900, 1050, 1200, 1500]),
            "average_speed_kmh": round(random.uniform(5, 25), 1),
            "max_climb_rate_ms": round(random.uniform(1.5, 4.0), 1),
            "max_descent_rate_ms": round(random.uniform(1.5, 4.5), 1),
            "wind_speed_knots": random.randint(0, 12),
            "wind_direction": random.choice(["N", "NE", "E", "SE", "S", "SW", "W", "NW"]),
            "temperature_c": round(random.uniform(12, 32), 1),
            "visibility_km": random.choice([5, 8, 10, 15, 20]),
            "passengers_count": int(booking.get("guests_count", 1) or 1),
            "passenger_weight_kg": random.randint(100, 1200),
            "fuel_used_liters": random.randint(30, 120),
            "burner_hours_added": round(random.uniform(0.5, 1.5), 1),
            "inflations_count": random.randint(1, 3),
            "basket_landing": random.choice(["Stand-up", "Soft", "Bumpy", "Fast", "Hops"]),
            "chase_vehicle_arrival_minutes": random.randint(5, 30),
            "champagne_toast": random.choice([True, True, False]),
            "flight_certificates_given": random.choice([True, True, False]),
            "photos_taken": random.randint(0, 200),
            "video_recorded": random.choice([False, True]),
            "incidents": random.choice([None, None, None, "Hard landing", "Minor burner issue", "Passenger motion sickness", "Wind change"]),
            "pilot_notes": random.choice(["", "Calm flight", "Great sunrise", "Smooth landing", "Lots of photos", "Guests loved it", "Wildlife spotted below"]),
            "currency": "SAR",
            "status": status or random.choice(["completed", "completed", "completed", "completed", "verified", "pending_review"]),
        }

    @keyword("Generate Balloon Maintenance Record")
    def generate_balloon_maintenance_record(self, balloon=None, maintenance_type=None, status=None):
        """Generates a balloon maintenance record with envelope, burner, basket tasks, parts, cost and status.

        Arguments:
        - ``balloon`` (default ``None``): Optional balloon value; the default or a generated value is used when omitted.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``work_order_number``, ``balloon_id``, ``balloon_name``, ``balloon_registration``, ``operator_name``, ``city``, ``maintenance_type``, ``scheduled_date``, ``started_at``, ``completed_at``, ``technician_name``, ``technician_certification``, ``tasks``, ``parts``, ``parts_total``, ``labor_hours``, ``labor_rate``, ``labor_total``, ``subtotal``, ``vat``, ``total``, ``currency``, ``downtime_hours``, ``balloon_grounded``, ``issue_found``, ``issue_resolved``, ``parts_ordered``, ``parts_eta_days``, ``annual_inspection_completed``, ``next_annual_inspection_due``, ``test_flight_passed``, ``next_maintenance_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Balloon Maintenance Record |
        """
        balloon = balloon or self.generate_hot_air_balloon()
        maintenance_type = maintenance_type or random.choice(["Envelope Inspection", "Burner Service", "Basket Inspection", "Annual Inspection", "Fuel System Check", "Instrument Check", "Envelope Repair", "Basket Repair", "Complete Overhaul", "Pre-Season Inspection"])
        scheduled = date.today() + timedelta(days=random.choice([-14, -3, 0, 0, 1, 2, 5, 10]))
        hours = round(random.uniform(1.0, 12.0), 1)
        parts = []
        for part, qty, unit in random.sample([("Envelope fabric patch", 1, random.uniform(200, 900)), ("Burner coil", 1, random.uniform(300, 1200)), ("Fuel hose", 2, random.uniform(80, 250)), ("Basket cable", 4, random.uniform(50, 180)), ("Instrument battery", 2, random.uniform(20, 80)), ("Wicker repair kit", 1, random.uniform(150, 400)), ("Burner gasket kit", 1, random.uniform(100, 300))], k=random.randint(0, 3)):
            parts.append({"part": part, "quantity": qty, "unit_price": round(unit, 2), "line_total": round(qty * unit, 2)})
        parts_total = round(sum(p["line_total"] for p in parts), 2)
        labor_rate = round(random.uniform(150, 400), 2)
        labor_total = round(hours * labor_rate, 2)
        subtotal = round(parts_total + labor_total, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        return {
            "maintenance_id": f"blmn_{secrets.token_hex(5)}",
            "work_order_number": f"BLM-{scheduled.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "balloon_id": balloon.get("balloon_id"),
            "balloon_name": balloon.get("name"),
            "balloon_registration": balloon.get("registration"),
            "operator_name": balloon.get("operator_name"),
            "city": balloon.get("city"),
            "maintenance_type": maintenance_type,
            "scheduled_date": scheduled.isoformat(),
            "started_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
            "completed_at": self._iso(self._now() - timedelta(hours=random.randint(0, 24))) if random.choice([False, True]) else None,
            "technician_name": self._person(),
            "technician_certification": random.choice(["CAA Licensed Engineer", "Balloon Technician", "Master Rigger", "Burner Specialist", "Fabric Repair Specialist", "Inspector"]),
            "tasks": random.sample(["Inspect envelope fabric", "Check load tapes", "Inspect burner hoses", "Check fuel tanks", "Inspect basket cables", "Check burner pressure", "Test instruments", "Inspect crown line", "Check quick release", "Inspect basket floor"], k=random.randint(2, 5)),
            "parts": parts,
            "parts_total": parts_total,
            "labor_hours": hours,
            "labor_rate": labor_rate,
            "labor_total": labor_total,
            "subtotal": subtotal,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "downtime_hours": round(hours * random.uniform(1.0, 2.0), 1),
            "balloon_grounded": random.choice([False, False, True]),
            "issue_found": random.choice([None, None, None, "Envelope seam wear", "Burner coil pitted", "Fuel hose cracked", "Crown line frayed", "Basket cable corrosion", "Instrument battery low"]),
            "issue_resolved": random.choice([True, True, True, False]),
            "parts_ordered": random.choice([False, False, True]),
            "parts_eta_days": random.randint(1, 21) if random.choice([False, True]) else None,
            "annual_inspection_completed": maintenance_type == "Annual Inspection" or random.choice([False, False, True]),
            "next_annual_inspection_due": (scheduled + timedelta(days=365)).isoformat() if random.choice([False, True]) else None,
            "test_flight_passed": random.choice([True, True, True, False]),
            "next_maintenance_date": (scheduled + timedelta(days=random.choice([30, 90, 180, 365]))).isoformat(),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "waiting_parts", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Passed annual inspection", "Envelope repaired", "Burner serviced", "Ground test passed", "Test flight passed", "Back in service next week"]),
        }

    @keyword("Generate Balloon Membership")
    def generate_balloon_membership(self, operator=None, passenger=None, tier=None, status=None):
        """Generates a balloon flight membership with tier, price, flight credits, benefits, dates and status.

        Arguments:
        - ``operator`` (default ``None``): Optional operator value; the default or a generated value is used when omitted.
        - ``passenger`` (default ``None``): Optional passenger value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``operator_id``, ``operator_name``, ``city``, ``passenger_id``, ``passenger_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``free_flights_included``, ``free_flights_used``, ``flight_discount_percent``, ``photo_video_discount_percent``, ``priority_booking``, ``free_hotel_pickup``, ``free_breakfast``, ``free_champagne_occasion``, ``private_basket_discount_percent``, ``guest_passes``, ``birthday_flight_discount``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Family``, ``Student``, ``Sky Club``, ``Platinum``.

        Example:
        | ${result}= | Generate Balloon Membership |
        """
        operator = operator or self.generate_balloon_operator()
        passenger = passenger or self.generate_balloon_passenger(city=operator.get("city"))
        tier = tier or random.choice(["Basic", "Silver", "Gold", "VIP", "Family", "Student", "Sky Club", "Platinum"])
        price_map = {"Basic": 499, "Silver": 999, "Gold": 1999, "VIP": 3499, "Family": 2999, "Student": 299, "Sky Club": 1499, "Platinum": 4999}
        price = round(float(price_map.get(tier, 999)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([90, 180, 365]))
        return {
            "membership_id": f"blms_{secrets.token_hex(5)}",
            "membership_number": f"BLM-{random.randint(100000, 999999)}",
            "operator_id": operator.get("operator_id"),
            "operator_name": operator.get("name"),
            "city": operator.get("city"),
            "passenger_id": passenger.get("passenger_id"),
            "passenger_name": passenger.get("name"),
            "phone": passenger.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Annual", "Seasonal", "Quarterly", "Lifetime"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "free_flights_included": {"Basic": 0, "Silver": 1, "Gold": 2, "VIP": 4, "Family": 4, "Student": 1, "Sky Club": 2, "Platinum": 6}.get(tier, 1),
            "free_flights_used": random.randint(0, 3),
            "flight_discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 20, "Family": 15, "Student": 10, "Sky Club": 15, "Platinum": 25}.get(tier, 10),
            "photo_video_discount_percent": random.choice([0, 10, 15, 20]),
            "priority_booking": tier in ("Gold", "VIP", "Sky Club", "Platinum"),
            "free_hotel_pickup": tier in ("Gold", "VIP", "Family", "Platinum") or random.choice([False, True]),
            "free_breakfast": tier in ("Gold", "VIP", "Platinum") or random.choice([False, True]),
            "free_champagne_occasion": random.choice([False, False, True]),
            "private_basket_discount_percent": random.choice([0, 10, 15, 20]),
            "guest_passes": random.randint(0, 3),
            "birthday_flight_discount": random.choice([True, True, False]),
            "loyalty_points": random.randint(0, 5000),
            "total_saved": round(random.uniform(0, 3000), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Sunrise regular", "VIP member", "Family membership", "Photography enthusiast", "Sky Club member", "Loves AlUla flights"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }
