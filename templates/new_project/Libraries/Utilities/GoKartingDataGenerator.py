import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class GoKartingDataGenerator:
    """
    Robot Framework library for go-karting test data: tracks, karts, drivers,
    session bookings, races, lap records, maintenance records and invoices.

    Examples:
    | ${track}= | Generate Go Karting Track | city=Riyadh |
    | ${kart}= | Generate Go Kart | track=${track} |
    | ${session}= | Generate Go Karting Session Booking | track=${track} | kart=${kart} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SESSION_TYPES = ["Arrive & Drive", "Practice Session", "Qualifying Session", "Race Session", "Grand Prix Experience", "Endurance Race", "Corporate Event", "Birthday Party", "Private Hire", "League Night", "Junior Session", "Two-Seater Experience", "Electric Kart Experience"]
    KART_CLASSES = ["Junior Kart", "Adult Kart", "Pro Kart", "Electric Kart", "Two-Seater Kart", "Rental Kart", "Race Kart", "Veteran Kart", "Heavyweight Kart", "Kids Kart"]
    KART_BRANDS = ["Sodi", "CRG", "Rotax", "Birel ART", "OTK", "Kosmic", "Tony Kart", "Praga", "Rimo", "BizKart"]
    ENGINE_TYPES = ["4-Stroke 270cc", "4-Stroke 390cc", "2-Stroke 125cc", "Electric 48V", "Electric 72V", "Twin Engine", "Rotax Max"]
    LICENSES = ["No License Required", "Junior License", "Adult License", "Pro License", "Competition License"]
    DRIVER_LEVELS = ["Beginner", "Beginner", "Intermediate", "Advanced", "Pro", "Racer"]
    SESSION_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "briefing", "on_track", "completed", "completed", "cancelled", "no_show"]
    MAINTENANCE_TYPES = ["Oil Change", "Brake Pads", "Tire Replacement", "Engine Service", "Chain Adjustment", "Battery Check", "Alignment", "Steering Check", "Seat Repair", "Full Inspection", "Battery Replacement"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    TRACK_NAMES = ["Riyadh Karting Circuit", "Desert Speedway", "Adrenaline Park", "Kart Zone", "Grand Prix Arena", "Throttle Track", "Velocity Karting", "King of Speed Circuit"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(GoKartingDataGenerator.FIRST_NAMES)} {random.choice(GoKartingDataGenerator.LAST_NAMES)}"

    @keyword("Get Go Karting Session Types")
    def get_go_karting_session_types(self):
        """Returns supported go-karting session types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Go Karting Session Types |
        """
        return list(self.SESSION_TYPES)

    @keyword("Get Go Karting Kart Classes")
    def get_go_karting_kart_classes(self):
        """Returns supported go-kart classes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Go Karting Kart Classes |
        """
        return list(self.KART_CLASSES)

    @keyword("Generate Go Karting Track")
    def generate_go_karting_track(self, name=None, city=None, status=None):
        """Generates a go-karting track with layout, karts, safety, pricing, facilities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``track_id``, ``track_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``opened_year``, ``area_sqm``, ``track_length_m``, ``track_width_m``, ``track_layout``, ``corners_count``, ``longest_straight_m``, ``direction``, ``indoor``, ``outdoor``, ``covered``, ``floodlights``, ``night_racing``, ``karts_count``, ``kart_classes``, ``engine_types``, ``electric_karts``, ``two_seaters``, ``kids_karts``, ``pit_bays``, ``race_control_room``, ``electronic_timing``, ``live_leaderboard``, ``onboard_cameras``, ``helmet_sizes``, ``suits_available``, ``gloves_available``, ``neck_braces``, ``lockers``, ``briefing_room``, ``cafe``, ``lounge``, ``simulator``, ``pro_shop``, ``parking_spaces``, ``arrive_drive_price_10min``, ``arrive_drive_price_15min``, ``race_price``, ``grand_prix_price``, ``corporate_package_price``, ``helmet_rental_price``, ``balance_required``, ``currency``, ``min_age``, ``min_height_cm``, ``max_weight_kg``, ``safety_briefing_required``, ``waiver_required``, ``first_aid_on_site``, ``track_marshal_count``, ``timing_system``, ``pit_bikes``, ``lap_record_time``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``staff_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Go Karting Track |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.TRACK_NAMES)} {city}"
        karts = random.randint(8, 80)
        return {
            "track_id": f"gktr_{secrets.token_hex(4)}",
            "track_code": f"GK-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@gokart.example.sa",
            "website": f"https://www.gokart_{secrets.token_hex(2)}.example.sa",
            "opened_year": random.randint(2008, 2024),
            "area_sqm": round(random.uniform(5000, 60000), 1),
            "track_length_m": random.choice([350, 450, 550, 650, 750, 850, 1000, 1200]),
            "track_width_m": random.choice([6, 7, 8, 9, 10, 12]),
            "track_layout": random.choice(["Technical", "Fast", "Balanced", "Indoor", "Outdoor", "Mixed", "Multilevel", "Drift"]),
            "corners_count": random.randint(6, 22),
            "longest_straight_m": random.choice([60, 80, 100, 120, 150]),
            "direction": random.choice(["Clockwise", "Counter-clockwise", "Reversible"]),
            "indoor": random.choice([True, False]),
            "outdoor": random.choice([True, False]),
            "covered": random.choice([True, False]),
            "floodlights": random.choice([True, True, False]),
            "night_racing": random.choice([True, True, False]),
            "karts_count": karts,
            "kart_classes": random.sample(self.KART_CLASSES, k=random.randint(4, 8)),
            "engine_types": random.sample(self.ENGINE_TYPES, k=random.randint(2, 5)),
            "electric_karts": random.choice([False, False, True]),
            "two_seaters": random.randint(0, 4),
            "kids_karts": random.randint(0, 10),
            "pit_bays": random.randint(2, 12),
            "race_control_room": random.choice([True, True, False]),
            "electronic_timing": random.choice([True, True, True, False]),
            "live_leaderboard": random.choice([True, True, False]),
            "onboard_cameras": random.choice([False, False, True]),
            "helmet_sizes": random.sample(["XS", "S", "M", "L", "XL", "XXL", "Kids"], k=random.randint(4, 7)),
            "suits_available": random.choice([True, True, False]),
            "gloves_available": random.choice([True, False]),
            "neck_braces": random.choice([True, True, False]),
            "lockers": random.choice([True, True, False]),
            "briefing_room": random.choice([True, True, False]),
            "cafe": random.choice([True, True, False]),
            "lounge": random.choice([True, True, False]),
            "simulator": random.choice([False, False, True]),
            "pro_shop": random.choice([False, False, True]),
            "parking_spaces": random.randint(20, 300),
            "arrive_drive_price_10min": round(random.uniform(60, 150), 2),
            "arrive_drive_price_15min": round(random.uniform(90, 200), 2),
            "race_price": round(random.uniform(150, 350), 2),
            "grand_prix_price": round(random.uniform(300, 900), 2),
            "corporate_package_price": round(random.uniform(1500, 12000), 2),
            "helmet_rental_price": round(random.uniform(0, 25), 2),
            "balance_required": random.choice([False, True]),
            "currency": "SAR",
            "min_age": random.choice([5, 6, 7, 8, 10, 12]),
            "min_height_cm": random.choice([110, 120, 125, 130, 140, 150]),
            "max_weight_kg": random.choice([100, 110, 120, 130, 140]),
            "safety_briefing_required": True,
            "waiver_required": True,
            "first_aid_on_site": random.choice([True, True, False]),
            "track_marshal_count": random.randint(3, 20),
            "timing_system": random.choice(["MyLaps", "Orbits", "Rimo Timing", "ChronoTrack", "Local Timing"]),
            "pit_bikes": random.randint(0, 3),
            "lap_record_time": random.choice(["00:48.321", "00:52.104", "00:56.880", "01:02.450", "01:08.761", "01:15.220"]),
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "staff_count": random.randint(8, 100),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 4000),
            "opening_hours": random.choice(["10:00-23:00", "10:00-00:00", "09:00-22:00", "11:00-01:00", "12:00-00:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Fast outdoor track", "Great for beginners", "Night racing available", "Pro kart league", "Corporate events", "New electric karts"]),
        }

    @keyword("Generate Go Kart")
    def generate_go_kart(self, track=None, kart_class=None, status=None):
        """Generates a go-kart with class, engine, specs, telemetry, condition, maintenance and status.

        Arguments:
        - ``track`` (default ``None``): Optional track value; the default or a generated value is used when omitted.
        - ``kart_class`` (default ``None``): Optional kart class value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``kart_id``, ``kart_code``, ``kart_number``, ``kart_class``, ``track_id``, ``track_name``, ``city``, ``brand``, ``model``, ``year``, ``engine_type``, ``electric``, ``battery_percent``, ``battery_voltage``, ``horsepower``, ``max_speed_kmh``, ``seats``, ``max_driver_weight_kg``, ``min_driver_age``, ``min_driver_height_cm``, ``chassis_number``, ``serial_number``, ``transponder_id``, ``telemetry_enabled``, ``lap_timer``, ``camera_installed``, ``led_lights``, ``tire_type``, ``tire_age_hours``, ``brake_pad_percent``, ``fuel_level_percent``, ``odometer_km``, ``engine_hours``, ``condition``, ``speed_limit_mode``, ``lap_record_time``, ``total_races``, ``sessions_today``, ``in_use``, ``battery_charging``, ``maintenance_due``, ``last_maintenance_date``, ``next_service_hours``, ``has_fault``, ``fault_description``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Go Kart |
        """
        track = track or self.generate_go_karting_track()
        kart_class = kart_class or random.choice(track.get("kart_classes", self.KART_CLASSES))
        if kart_class not in self.KART_CLASSES:
            kart_class = "Adult Kart"
        brand = random.choice(self.KART_BRANDS)
        engine = random.choice(self.ENGINE_TYPES)
        electric = "Electric" in engine or "Electric" in kart_class
        return {
            "kart_id": f"gkr_{secrets.token_hex(4)}",
            "kart_code": f"K-{random.randint(1, 200):03d}",
            "kart_number": random.randint(1, 200),
            "kart_class": kart_class,
            "track_id": track.get("track_id"),
            "track_name": track.get("name"),
            "city": track.get("city"),
            "brand": brand,
            "model": random.choice(["SR4", "SR5", "RX-7", "DD2", "Evo", "Centurion", "Mondo", "Thunder", "Vortex"]),
            "year": random.randint(2012, 2026),
            "engine_type": engine,
            "electric": electric,
            "battery_percent": random.randint(15, 100) if electric else None,
            "battery_voltage": random.choice([48, 60, 72]) if electric else None,
            "horsepower": random.choice([6.5, 9, 13, 15, 20, 30]) if not electric else random.choice([8, 10, 15]),
            "max_speed_kmh": random.choice([55, 65, 70, 80, 90, 110]),
            "seats": 2 if "Two-Seater" in kart_class else 1,
            "max_driver_weight_kg": random.choice([90, 100, 110, 120, 130]),
            "min_driver_age": random.choice([5, 6, 7, 8, 12, 16]),
            "min_driver_height_cm": random.choice([110, 120, 125, 130, 140]),
            "chassis_number": f"CH-{random.randint(100000, 999999)}",
            "serial_number": f"GK-{secrets.token_hex(4).upper()}",
            "transponder_id": f"TR-{random.randint(10000, 99999)}",
            "telemetry_enabled": random.choice([True, True, False]),
            "lap_timer": random.choice([True, True, False]),
            "camera_installed": random.choice([False, False, True]),
            "led_lights": random.choice([True, False]),
            "tire_type": random.choice(["Slick", "Intermediate", "Wet", "Street", "Hard Compound", "Soft Compound"]),
            "tire_age_hours": round(random.uniform(0, 80), 1),
            "brake_pad_percent": random.randint(15, 100),
            "fuel_level_percent": random.randint(15, 100) if not electric else None,
            "odometer_km": random.randint(20, 12000),
            "engine_hours": round(random.uniform(0, 1500), 1),
            "condition": random.choice(["excellent", "good", "good", "fair", "needs_service"]),
            "speed_limit_mode": random.choice(["Junior", "Standard", "Sport", "Pro", "Unlimited"]),
            "lap_record_time": random.choice(["00:48.321", "00:52.104", "00:56.880", "01:02.450", "01:08.761"]),
            "total_races": random.randint(10, 8000),
            "sessions_today": random.randint(0, 24),
            "in_use": random.choice([False, False, False, True]),
            "battery_charging": electric and random.choice([False, True]),
            "maintenance_due": random.choice([False, False, True]),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "next_service_hours": round(random.uniform(10, 100), 1),
            "has_fault": random.choice([False, False, False, True]),
            "fault_description": random.choice([None, None, None, "Brake squeak", "Slow throttle response", "Steering pull", "Battery drain", "Seat loose", "Tire wear"]),
            "currency": "SAR",
            "status": status or random.choice(["available", "available", "available", "in_use", "charging", "maintenance", "out_of_service"]),
            "notes": random.choice(["", "Fastest kart in fleet", "Great for beginners", "New tires", "Needs steering check", "Popular kart", "Junior kart"]),
        }

    @keyword("Generate Go Kart Driver")
    def generate_go_kart_driver(self, name=None, driver_level=None, city=None, status=None):
        """Generates a go-kart driver with license, experience, stats, preferences, contacts and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``driver_level`` (default ``None``): Optional driver level value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``driver_id``, ``driver_code``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``emergency_contact``, ``emergency_phone``, ``height_cm``, ``weight_kg``, ``license_type``, ``license_number``, ``license_expiry``, ``driver_level``, ``years_experience``, ``sessions_completed``, ``total_laps``, ``best_lap_time``, ``average_lap_time``, ``wins_count``, ``podiums_count``, ``races_count``, ``favorite_kart_class``, ``preferred_track``, ``driving_style``, ``team_name``, ``has_own_helmet``, ``has_own_suit``, ``has_own_gloves``, ``height_fits_adult_kart``, ``medical_conditions``, ``waiver_signed``, ``preferred_session_type``, ``preferred_time``, ``loyalty_points``, ``membership_tier``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Go Kart Driver |
        """
        name = name or self._person()
        driver_level = driver_level or random.choice(self.DRIVER_LEVELS)
        if driver_level not in self.DRIVER_LEVELS:
            driver_level = "Beginner"
        city = city or random.choice(self.CITIES)
        age = random.randint(8, 65)
        return {
            "driver_id": f"gkdr_{secrets.token_hex(4)}",
            "driver_code": f"DRV-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"driver_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "height_cm": random.randint(110, 195),
            "weight_kg": random.randint(20, 125),
            "license_type": random.choice(self.LICENSES),
            "license_number": f"KL-{random.randint(100000, 999999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 900))).isoformat(),
            "driver_level": driver_level,
            "years_experience": random.randint(0, 25),
            "sessions_completed": random.randint(0, 400),
            "total_laps": random.randint(0, 5000),
            "best_lap_time": random.choice([None, "00:52.104", "00:58.440", "01:02.220", "01:08.110", "01:14.880"]),
            "average_lap_time": random.choice([None, "00:56.300", "01:02.800", "01:08.950", "01:16.200"]),
            "wins_count": random.randint(0, 120),
            "podiums_count": random.randint(0, 200),
            "races_count": random.randint(0, 250),
            "favorite_kart_class": random.choice(self.KART_CLASSES),
            "preferred_track": random.choice(self.TRACK_NAMES),
            "driving_style": random.choice(["Smooth", "Aggressive", "Late braker", "Early accelerator", "Defensive", "Overtaker"]),
            "team_name": random.choice([None, None, "Desert Racers", "Riyadh Speed", "Redline Team", "Slipstream"]),
            "has_own_helmet": random.choice([True, False]),
            "has_own_suit": random.choice([False, False, True]),
            "has_own_gloves": random.choice([False, True]),
            "height_fits_adult_kart": random.randint(110, 195) >= 130,
            "medical_conditions": random.sample(["None", "None", "Asthma", "Back pain", "Heart condition", "Neck injury", "Pregnancy"], k=random.randint(1, 2)),
            "waiver_signed": random.choice([True, True, True, False]),
            "preferred_session_type": random.choice(self.SESSION_TYPES),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Night", "Weekend"]),
            "loyalty_points": random.randint(0, 5000),
            "membership_tier": random.choice(["Guest", "Basic", "Silver", "Gold", "VIP", "Season Pass"]),
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Google", "Corporate event", "Competition"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive", "suspended"]),
            "notes": random.choice(["", "Very competitive", "Good with kids", "Season pass holder", "Team driver", "First time driving", "Prefers night sessions"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 1000))),
        }

    @keyword("Generate Go Karting Session Booking")
    def generate_go_karting_session_booking(self, track=None, driver=None, kart=None, session_type=None, days_from_now=None, status=None):
        """Generates a go-karting session booking with schedule, drivers, karts, gear, pricing, payment and status.

        Arguments:
        - ``track`` (default ``None``): Optional track value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``kart`` (default ``None``): Optional kart value; the default or a generated value is used when omitted.
        - ``session_type`` (default ``None``): Optional session type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``track_id``, ``track_name``, ``city``, ``driver_id``, ``driver_name``, ``driver_phone``, ``driver_age``, ``drivers_count``, ``kart_id``, ``kart_code``, ``kart_class``, ``session_type``, ``session_date``, ``start_time``, ``start_at``, ``end_at``, ``track_minutes``, ``briefing_minutes``, ``total_duration_minutes``, ``laps_per_session``, ``practice_included``, ``qualifying_included``, ``race_included``, ``kart_assignment_by``, ``helmet_rentals``, ``helmet_fee``, ``suit_rentals``, ``gloves_rentals``, ``neck_brace_rentals``, ``gear_available``, ``waiver_signed``, ``safety_briefing_completed``, ``briefing_language``, ``price_per_driver``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``customer_name``, ``corporate_company``, ``birthday_guest_of_honor``, ``starting_position``, ``checked_in``, ``checked_in_at``, ``locker_number``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Go Karting Session Booking |
        """
        track = track or self.generate_go_karting_track()
        driver = driver or self.generate_go_kart_driver(city=track.get("city"))
        kart = kart or self.generate_go_kart(track=track)
        session_type = session_type or random.choice(self.SESSION_TYPES)
        if session_type not in self.SESSION_TYPES:
            session_type = "Arrive & Drive"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(10, 22)
        drivers_count = random.randint(1, 8)
        duration = {"Arrive & Drive": 15, "Practice Session": 15, "Qualifying Session": 10, "Race Session": 25, "Grand Prix Experience": 45, "Endurance Race": 120, "Corporate Event": 90, "Birthday Party": 90, "Private Hire": 60, "League Night": 30, "Junior Session": 15, "Two-Seater Experience": 15, "Electric Kart Experience": 15}.get(session_type, 20)
        unit = float(track.get("arrive_drive_price_15min", 120))
        if session_type in ("Race Session", "Qualifying Session"):
            unit = float(track.get("race_price", 220))
        elif session_type in ("Grand Prix Experience", "Endurance Race"):
            unit = float(track.get("grand_prix_price", 500))
        elif session_type in ("Corporate Event", "Private Hire", "Birthday Party"):
            unit = float(track.get("corporate_package_price", 2500))
        subtotal = round(unit * (1 if session_type in ("Corporate Event", "Private Hire", "Birthday Party") else drivers_count), 2)
        helmet_rentals = random.randint(0, drivers_count)
        helmet_fee = round(helmet_rentals * float(track.get("helmet_rental_price", 0) or 0), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal + helmet_fee - discount) * 0.15, 2)
        total = round(subtotal + helmet_fee - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        return {
            "booking_id": f"gkbk_{secrets.token_hex(5)}",
            "booking_reference": f"GKB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "track_id": track.get("track_id"),
            "track_name": track.get("name"),
            "city": track.get("city"),
            "driver_id": driver.get("driver_id"),
            "driver_name": driver.get("name"),
            "driver_phone": driver.get("phone"),
            "driver_age": driver.get("age"),
            "drivers_count": drivers_count,
            "kart_id": kart.get("kart_id"),
            "kart_code": kart.get("kart_code"),
            "kart_class": kart.get("kart_class"),
            "session_type": session_type,
            "session_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration + 15)),
            "track_minutes": duration,
            "briefing_minutes": 15,
            "total_duration_minutes": duration + 15,
            "laps_per_session": random.choice([8, 10, 12, 15, 20, 30, 40]) if session_type not in ("Endurance Race", "Grand Prix Experience") else random.choice([40, 60, 80, 100]),
            "practice_included": session_type in ("Race Session", "Grand Prix Experience", "Endurance Race", "Corporate Event"),
            "qualifying_included": session_type in ("Race Session", "Grand Prix Experience", "League Night"),
            "race_included": session_type in ("Race Session", "Grand Prix Experience", "Endurance Race", "League Night", "Birthday Party"),
            "kart_assignment_by": random.choice(["Random", "Pre-assigned", "Qualifying fastest", "Team Captain"]),
            "helmet_rentals": helmet_rentals,
            "helmet_fee": helmet_fee,
            "suit_rentals": random.randint(0, drivers_count) if track.get("suits_available") else 0,
            "gloves_rentals": random.randint(0, drivers_count) if track.get("gloves_available") else 0,
            "neck_brace_rentals": random.randint(0, drivers_count) if track.get("neck_braces") else 0,
            "gear_available": random.choice([True, True, False]),
            "waiver_signed": random.choice([True, True, True, False]),
            "safety_briefing_completed": random.choice([True, True, False]) if day <= date.today() else False,
            "briefing_language": random.choice(["Arabic", "English", "Bilingual"]),
            "price_per_driver": unit,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "RACE10", "FIRST15", "TEAM20"]),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Bank Transfer", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Website", "App", "Phone", "Walk-in", "WhatsApp", "Corporate Booking"]),
            "customer_name": random.choice([None, driver.get("name"), self._person()]),
            "corporate_company": random.choice([None, None, None, "Gulf Tech", "Saudi Retail Group", "Oasis Logistics", "Desert Energy"]) if session_type == "Corporate Event" else None,
            "birthday_guest_of_honor": self._person() if session_type == "Birthday Party" else None,
            "starting_position": random.randint(1, 8) if session_type in ("Race Session", "League Night") else None,
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 45))) if day <= date.today() and random.choice([False, True]) else None,
            "locker_number": f"L-{random.randint(1, 100):03d}" if random.choice([False, True]) else None,
            "status": status or random.choice(self.SESSION_STATUSES),
            "notes": random.choice(["", "First time driving", "Birthday group", "Corporate event", "Helmet size M", "Needs junior kart", "Requests fastest kart"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Go Kart Race")
    def generate_go_kart_race(self, track=None, session=None, race_type=None, status=None):
        """Generates a go-kart race with schedule, heats, drivers, results, podium, penalties and status.

        Arguments:
        - ``track`` (default ``None``): Optional track value; the default or a generated value is used when omitted.
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.
        - ``race_type`` (default ``None``): Optional race type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``race_id``, ``race_number``, ``track_id``, ``track_name``, ``city``, ``session_id``, ``booking_reference``, ``race_type``, ``race_date``, ``start_time``, ``duration_minutes``, ``drivers_count``, ``karts_used``, ``laps_per_heat``, ``heats_count``, ``practice_minutes``, ``qualifying_minutes``, ``formation``, ``starting_grid``, ``results``, ``winner_name``, ``winning_kart``, ``fastest_lap_time``, ``fastest_lap_driver``, ``podium``, ``podium_trophies``, ``medals``, ``prize_awarded``, ``prize_description``, ``penalties_count``, ``penalty_details``, ``yellow_flags``, ``red_flags``, ``safety_car_deployments``, ``overtakes``, ``fastest_lap_bonus_point``, ``track_conditions``, ``temperature_c``, ``live_streamed``, ``photos_taken``, ``race_director``, ``steward_notes``, ``status``, ``notes``, ``position``, ``driver_name``.

        Example:
        | ${result}= | Generate Go Kart Race |
        """
        track = track or self.generate_go_karting_track()
        session = session or self.generate_go_karting_session_booking(track=track)
        race_type = race_type or random.choice(["Sprint Race", "Grand Prix", "Endurance Race", "Qualifying", "Time Attack", "Team Relay", "Head-to-Head", "Junior Race"])
        drivers_count = random.randint(4, 16)
        laps = random.choice([8, 10, 12, 15, 20, 25])
        results = []
        for position in range(1, min(6, drivers_count) + 1):
            results.append({"position": position, "driver_name": self._person(), "kart_number": random.randint(1, 200), "laps": laps, "total_time": f"{laps * random.uniform(48, 75):.3f}", "best_lap": f"00:{random.randint(48, 75)}.{random.randint(100, 999)}", "points": max(1, 10 - position + random.choice([0, 0, 1]))})
        return {
            "race_id": f"gkrc_{secrets.token_hex(5)}",
            "race_number": f"RACE-{random.randint(100000, 999999)}",
            "track_id": track.get("track_id"),
            "track_name": track.get("name"),
            "city": track.get("city"),
            "session_id": session.get("session_id"),
            "booking_reference": session.get("booking_reference"),
            "race_type": race_type,
            "race_date": session.get("session_date", date.today().isoformat()),
            "start_time": session.get("start_time", "18:00"),
            "duration_minutes": random.choice([15, 20, 25, 30, 45, 60, 120]),
            "drivers_count": drivers_count,
            "karts_used": random.randint(drivers_count, drivers_count + 4),
            "laps_per_heat": laps,
            "heats_count": random.choice([1, 1, 2, 3, 4]),
            "practice_minutes": random.choice([0, 5, 10, 15]),
            "qualifying_minutes": random.choice([0, 5, 10]),
            "formation": random.choice(["Grid", "Rolling Start", "Standing Start", "Random Draw"]),
            "starting_grid": [{"position": i + 1, "driver_name": self._person()} for i in range(min(5, drivers_count))],
            "results": results,
            "winner_name": results[0]["driver_name"] if results else self._person(),
            "winning_kart": results[0]["kart_number"] if results else random.randint(1, 200),
            "fastest_lap_time": results[0]["best_lap"] if results else "00:52.104",
            "fastest_lap_driver": results[0]["driver_name"] if results else self._person(),
            "podium": results[:3],
            "podium_trophies": random.choice([True, True, False]),
            "medals": random.choice([True, False]),
            "prize_awarded": random.choice([True, True, False]),
            "prize_description": random.choice([None, None, "Trophy + free session", "Medal + voucher", "Champion of the day", "Cash voucher"]),
            "penalties_count": random.randint(0, 3),
            "penalty_details": random.sample(["5-second penalty for contact", "False start", "Track limits", "Unsafe re-entry", "Ignoring blue flag"], k=random.randint(0, 2)),
            "yellow_flags": random.randint(0, 4),
            "red_flags": random.randint(0, 1),
            "safety_car_deployments": random.randint(0, 2),
            "overtakes": random.randint(2, 30),
            "fastest_lap_bonus_point": random.choice([True, True, False]),
            "track_conditions": random.choice(["Dry", "Dry", "Warm", "Windy", "Night", "Wet", "Indoor"]),
            "temperature_c": round(random.uniform(20, 42), 1),
            "live_streamed": random.choice([False, False, True]),
            "photos_taken": random.randint(0, 40),
            "race_director": self._person(),
            "steward_notes": random.choice(["", "Clean race", "Close battle for second", "Penalty issued for contact", "Yellow flag on turn 4", "New track record"]),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Great finish", "Podium decided on last lap", "Close points battle", "New fastest lap", "Corporate group booked"]),
        }

    @keyword("Generate Go Kart Lap Record")
    def generate_go_kart_lap_record(self, track=None, driver=None, kart=None, session=None):
        """Generates a lap timing record with lap time, sector times, position, conditions and telemetry.

        Arguments:
        - ``track`` (default ``None``): Optional track value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``kart`` (default ``None``): Optional kart value; the default or a generated value is used when omitted.
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``lap_record_id``, ``lap_number``, ``track_id``, ``track_name``, ``city``, ``session_id``, ``booking_reference``, ``driver_id``, ``driver_name``, ``kart_id``, ``kart_code``, ``kart_class``, ``lap_time``, ``lap_time_ms``, ``sector_1_time``, ``sector_2_time``, ``sector_3_time``, ``sector_1_best``, ``sector_2_best``, ``sector_3_best``, ``is_personal_best``, ``is_session_best``, ``is_track_record``, ``position_at_lap_end``, ``gap_to_leader_seconds``, ``avg_speed_kmh``, ``top_speed_kmh``, ``max_rpm``, ``battery_used_percent``, ``g_force_max``, ``braking_events``, ``full_throttle_percent``, ``track_conditions``, ``temperature_c``, ``tire_type``, ``telemetry_recorded``, ``video_url``, ``timestamp``, ``marshal_verified``, ``notes``.

        Example:
        | ${result}= | Generate Go Kart Lap Record |
        """
        track = track or self.generate_go_karting_track()
        driver = driver or self.generate_go_kart_driver(city=track.get("city"))
        kart = kart or self.generate_go_kart(track=track)
        session = session or self.generate_go_karting_session_booking(track=track, driver=driver, kart=kart)
        seconds = round(random.uniform(46, 85), 3)
        minutes = int(seconds // 60)
        rem = seconds - minutes * 60
        lap_time = f"0{minutes}:{rem:06.3f}"
        return {
            "lap_record_id": f"gklr_{secrets.token_hex(5)}",
            "lap_number": random.randint(1, 40),
            "track_id": track.get("track_id"),
            "track_name": track.get("name"),
            "city": track.get("city"),
            "session_id": session.get("session_id"),
            "booking_reference": session.get("booking_reference"),
            "driver_id": driver.get("driver_id"),
            "driver_name": driver.get("name"),
            "kart_id": kart.get("kart_id"),
            "kart_code": kart.get("kart_code"),
            "kart_class": kart.get("kart_class"),
            "lap_time": lap_time,
            "lap_time_ms": int(seconds * 1000),
            "sector_1_time": f"00:{round(seconds / 3, 3):06.3f}",
            "sector_2_time": f"00:{round(seconds / 3, 3):06.3f}",
            "sector_3_time": f"00:{round(seconds / 3, 3):06.3f}",
            "sector_1_best": random.choice([True, False]),
            "sector_2_best": random.choice([True, False]),
            "sector_3_best": random.choice([True, False]),
            "is_personal_best": random.choice([False, False, True]),
            "is_session_best": random.choice([False, False, True]),
            "is_track_record": random.choice([False, False, False, True]),
            "position_at_lap_end": random.randint(1, 12),
            "gap_to_leader_seconds": round(random.uniform(0, 15), 3),
            "avg_speed_kmh": round(random.uniform(45, 95), 1),
            "top_speed_kmh": round(random.uniform(65, 125), 1),
            "max_rpm": random.randint(3500, 6500) if not kart.get("electric") else None,
            "battery_used_percent": round(random.uniform(1, 8), 1) if kart.get("electric") else None,
            "g_force_max": round(random.uniform(0.8, 2.4), 1),
            "braking_events": random.randint(3, 14),
            "full_throttle_percent": round(random.uniform(30, 75), 1),
            "track_conditions": random.choice(["Dry", "Dry", "Warm", "Windy", "Night", "Wet"]),
            "temperature_c": round(random.uniform(20, 42), 1),
            "tire_type": kart.get("tire_type", random.choice(["Slick", "Intermediate", "Wet", "Street"])),
            "telemetry_recorded": random.choice([True, True, False]),
            "video_url": f"https://cdn.gokart.example.sa/laps/{secrets.token_hex(4)}.mp4" if random.choice([False, False, True]) else None,
            "timestamp": self._iso(self._now() - timedelta(minutes=random.randint(1, 300))),
            "marshal_verified": random.choice([True, True, True, False]),
            "notes": random.choice(["", "Clean lap", "Drafting on straight", "Late braking into turn 3", "New personal best", "Sliding through hairpin"]),
        }

    @keyword("Generate Go Kart Maintenance Record")
    def generate_go_kart_maintenance_record(self, kart=None, track=None, maintenance_type=None, status=None):
        """Generates a go-kart maintenance record with tasks, parts, labor, downtime, technician and status.

        Arguments:
        - ``kart`` (default ``None``): Optional kart value; the default or a generated value is used when omitted.
        - ``track`` (default ``None``): Optional track value; the default or a generated value is used when omitted.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``work_order_number``, ``kart_id``, ``kart_code``, ``kart_class``, ``track_id``, ``track_name``, ``city``, ``maintenance_type``, ``scheduled_date``, ``started_at``, ``completed_at``, ``technician_name``, ``technician_certification``, ``tasks``, ``parts``, ``parts_total``, ``labor_hours``, ``labor_rate``, ``labor_total``, ``subtotal``, ``vat``, ``total``, ``currency``, ``downtime_hours``, ``odometer_km``, ``engine_hours_at_service``, ``issue_found``, ``issue_resolved``, ``parts_ordered``, ``parts_eta_days``, ``kart_out_of_service``, ``test_drive_passed``, ``next_maintenance_date``, ``next_service_hours``, ``cost_center``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Go Kart Maintenance Record |
        """
        track = track or self.generate_go_karting_track()
        kart = kart or self.generate_go_kart(track=track)
        maintenance_type = maintenance_type or random.choice(self.MAINTENANCE_TYPES)
        if maintenance_type not in self.MAINTENANCE_TYPES:
            maintenance_type = "Oil Change"
        scheduled = date.today() + timedelta(days=random.choice([-10, -2, 0, 0, 1, 2, 3, 5]))
        hours = round(random.uniform(0.2, 4.0), 1)
        parts = []
        for part, qty, unit in random.sample([("Engine oil", 1, random.uniform(30, 80)), ("Brake pads", 2, random.uniform(50, 120)), ("Tires", 4, random.uniform(80, 250)), ("Chain", 1, random.uniform(40, 120)), ("Battery", 1, random.uniform(250, 650)), ("Spark plug", 1, random.uniform(20, 60)), ("Seat bolts", 4, random.uniform(5, 20)), ("Steering bushings", 2, random.uniform(25, 80))], k=random.randint(0, 3)):
            parts.append({"part": part, "quantity": qty, "unit_price": round(unit, 2), "line_total": round(qty * unit, 2)})
        parts_total = round(sum(p["line_total"] for p in parts), 2)
        labor_rate = round(random.uniform(80, 250), 2)
        labor_total = round(hours * labor_rate, 2)
        subtotal = round(parts_total + labor_total, 2)
        vat = round(subtotal * 0.15, 2)
        total = round(subtotal + vat, 2)
        return {
            "maintenance_id": f"gkmn_{secrets.token_hex(5)}",
            "work_order_number": f"GKM-{scheduled.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "kart_id": kart.get("kart_id"),
            "kart_code": kart.get("kart_code"),
            "kart_class": kart.get("kart_class"),
            "track_id": track.get("track_id"),
            "track_name": track.get("name"),
            "city": track.get("city"),
            "maintenance_type": maintenance_type,
            "scheduled_date": scheduled.isoformat(),
            "started_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
            "completed_at": self._iso(self._now() - timedelta(hours=random.randint(0, 24))) if random.choice([False, True]) else None,
            "technician_name": self._person(),
            "technician_certification": random.choice(["Kart Mechanic", "Master Technician", "Electric Specialist", "Engine Specialist", "Apprentice"]),
            "tasks": random.sample(["Drain and replace oil", "Inspect brake pads", "Tighten chassis bolts", "Clean air filter", "Check chain tension", "Replace spark plug", "Test throttle response", "Check steering alignment", "Inspect tires for wear", "Test brakes", "Charge battery", "Test safety cut-off"], k=random.randint(2, 5)),
            "parts": parts,
            "parts_total": parts_total,
            "labor_hours": hours,
            "labor_rate": labor_rate,
            "labor_total": labor_total,
            "subtotal": subtotal,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "downtime_hours": round(hours * random.uniform(1.0, 1.8), 1),
            "odometer_km": kart.get("odometer_km", random.randint(0, 10000)),
            "engine_hours_at_service": kart.get("engine_hours", round(random.uniform(0, 1000), 1)),
            "issue_found": random.choice([None, None, None, "Worn brake pads", "Loose steering", "Chain stretched", "Weak battery", "Tire damage", "Cracked seat", "Throttle sticking"]),
            "issue_resolved": random.choice([True, True, False]),
            "parts_ordered": random.choice([False, False, True]),
            "parts_eta_days": random.randint(1, 10) if random.choice([False, True]) else None,
            "kart_out_of_service": random.choice([False, False, True]),
            "test_drive_passed": random.choice([True, True, True, False]),
            "next_maintenance_date": (scheduled + timedelta(days=random.choice([7, 14, 30, 60]))).isoformat(),
            "next_service_hours": round(random.uniform(10, 100), 1),
            "cost_center": random.choice(["Fleet", "Track Operations", "Workshop", "Warranty"]),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "waiting_parts", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Runs great now", "Needs new tires soon", "Test drive passed", "Kart back on track", "Waiting for battery delivery"]),
        }

    @keyword("Generate Go Karting Invoice")
    def generate_go_karting_invoice(self, track=None, booking=None, discount_percent=None, status=None):
        """Generates a go-karting invoice with session, gear, race, discount, VAT, payment and status.

        Arguments:
        - ``track`` (default ``None``): Optional track value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``track_id``, ``track_name``, ``city``, ``booking_id``, ``booking_reference``, ``driver_id``, ``driver_name``, ``customer_name``, ``customer_phone``, ``invoice_date``, ``due_date``, ``service_date``, ``session_type``, ``drivers_count``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``promo_code``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_applied``, ``corporate_account``, ``company_name``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Go Karting Invoice |
        """
        track = track or self.generate_go_karting_track()
        booking = booking or self.generate_go_karting_session_booking(track=track)
        lines = [
            {"description": f"{booking.get('session_type')} x {booking.get('drivers_count')} driver(s) - {booking.get('session_date')}", "quantity": 1, "unit_price": float(booking.get("subtotal", 0) or 0), "line_total": round(float(booking.get("subtotal", 0) or 0), 2)},
        ]
        helmet_fee = float(booking.get("helmet_fee", 0) or 0)
        if helmet_fee > 0:
            lines.append({"description": f"Helmet rentals x {booking.get('helmet_rentals', 0)}", "quantity": 1, "unit_price": helmet_fee, "line_total": round(helmet_fee, 2)})
        if booking.get("suit_rentals", 0):
            lines.append({"description": "Race suit rentals", "quantity": 1, "unit_price": round(booking.get("suit_rentals", 0) * 35.0, 2), "line_total": round(booking.get("suit_rentals", 0) * 35.0, 2)})
        if booking.get("gloves_rentals", 0):
            lines.append({"description": "Gloves rentals", "quantity": 1, "unit_price": round(booking.get("gloves_rentals", 0) * 15.0, 2), "line_total": round(booking.get("gloves_rentals", 0) * 15.0, 2)})
        if booking.get("neck_brace_rentals", 0):
            lines.append({"description": "Neck brace rentals", "quantity": 1, "unit_price": round(booking.get("neck_brace_rentals", 0) * 10.0, 2), "line_total": round(booking.get("neck_brace_rentals", 0) * 10.0, 2)})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0, 15.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"gkinv_{secrets.token_hex(5)}",
            "invoice_number": f"GKI-{today.year}-{random.randint(100000, 999999)}",
            "track_id": track.get("track_id"),
            "track_name": track.get("name"),
            "city": track.get("city"),
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "driver_id": booking.get("driver_id"),
            "driver_name": booking.get("driver_name"),
            "customer_name": booking.get("driver_name") or booking.get("customer_name"),
            "customer_phone": booking.get("driver_phone"),
            "invoice_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 7, 15, 30]))).isoformat(),
            "service_date": booking.get("session_date"),
            "session_type": booking.get("session_type"),
            "drivers_count": booking.get("drivers_count"),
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
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Bank Transfer", "Gift Card"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "deposit_applied": float(booking.get("deposit_paid", 0) or 0),
            "corporate_account": booking.get("corporate_company") is not None,
            "company_name": booking.get("corporate_company"),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "disputed", "void"]),
            "notes": random.choice(["", "Thank you for racing with us", "Corporate billing", "Group discount applied", "Gear rentals included", "Helmet deposit refunded"]),
        }
