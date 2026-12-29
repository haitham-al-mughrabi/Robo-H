import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SkiResortDataGenerator:
    """
    Robot Framework library for ski-resort test data: resorts, slopes, lifts,
    lift tickets, equipment rentals, ski lessons, snow reports and incidents.

    Examples:
    | ${resort}= | Generate Ski Resort | region=Alps |
    | ${slope}= | Generate Ski Slope | resort=${resort} | difficulty=Blue |
    | ${ticket}= | Generate Ski Lift Ticket | resort=${resort} | days=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SLOPE_DIFFICULTIES = ["Green", "Blue", "Blue", "Red", "Black", "Double Black", "Freeride"]
    LIFT_TYPES = ["Gondola", "Chairlift", "Express Chairlift", "T-Bar", "Drag Lift", "Magic Carpet", "Funicular", "Surface Lift", "Bubble Chairlift", "Cable Car"]
    TICKET_TYPES = ["Day Pass", "Half-Day Pass", "Multi-Day Pass", "Season Pass", "Beginner Package", "Family Pass", "Night Skiing Pass", "Ski + Spa Pass"]
    EQUIPMENT_TYPES = ["Alpine Skis", "Snowboard", "Ski Boots", "Snowboard Boots", "Helmet", "Ski Poles", "Goggles", "Ski Jacket", "Ski Pants", "Full Package", "Snowshoes", "Touring Skis"]
    LESSON_LEVELS = ["First Timer", "Beginner", "Novice", "Intermediate", "Advanced", "Expert", "Private Coaching"]
    LESSON_TYPES = ["Group Lesson", "Private Lesson", "Kids Camp", "Adults Group", "Women's Clinic", "Race Training", "Freestyle Clinic", "Private Family"]
    SNOW_CONDITIONS = ["machine_groomed", "powder", "packed_powder", "hard_packed", "icy", "spring_snow", "wet_snow", "closed"]
    INCIDENT_TYPES = ["Fall", "Collision", "Equipment Failure", "Medical", "Lost Skier", "Chairlift Stopped", "Avalanche Near Miss", "Boundary Violation", "Hypothermia"]
    REGIONS = ["Alps", "Asir Mountains", "Trojena", "Rocky Mountains", "Dolomites", "Andes", "Pyrenees", "Himalayas", "Caucasus", "Scandinavian Mountains"]
    RESORT_NAMES = ["Snowline Resort", "Alpine Ridge", "Trojena Peaks", "Summit Heights", "Frost Valley", "Asir Snow Park", "Highland Slopes", "Crystal Peak"]
    CITIES = ["Tabuk", "Abha", "Riyadh", "Jeddah", "Dammam", "Makkah"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SLOPE_NAMES = ["Eagle Run", "Long Mile", "Sunny Bowl", "North Face", "Forest Trail", "Panorama", "Family Hill", "Black Diamond", "Summit Ridge", "Blue Creek", "Cloud Nine", "Powder Alley", "Pine Glade", "Twin Peaks"]
    LIFT_NAMES = ["Summit Express", "Village Gondola", "Glacier Chair", "Sunrise Lift", "Forest Quad", "Ridge Express", "Meadow Bubble", "Top Station Cable Car", "Beginner Carpet", "North T-Bar"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SkiResortDataGenerator.FIRST_NAMES)} {random.choice(SkiResortDataGenerator.LAST_NAMES)}"

    @keyword("Get Ski Slope Difficulties")
    def get_ski_slope_difficulties(self):
        """Returns supported ski slope difficulty ratings.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ski Slope Difficulties |
        """
        return list(self.SLOPE_DIFFICULTIES)

    @keyword("Get Ski Lift Types")
    def get_ski_lift_types(self):
        """Returns supported ski lift types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ski Lift Types |
        """
        return list(self.LIFT_TYPES)

    @keyword("Generate Ski Resort")
    def generate_ski_resort(self, name=None, region=None, status=None):
        """Generates a ski resort with elevation, slopes, lifts, season, facilities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``resort_id``, ``resort_code``, ``name``, ``region``, ``country``, ``nearest_city``, ``address``, ``latitude``, ``longitude``, ``base_elevation_m``, ``top_elevation_m``, ``vertical_drop_m``, ``skiable_area_hectares``, ``longest_run_km``, ``slopes_count``, ``lifts_count``, ``beginner_slopes``, ``intermediate_slopes``, ``advanced_slopes``, ``freeride_zones``, ``snowmaking_cannons``, ``terrain_park``, ``night_skiing``, ``season_start_month``, ``season_end_month``, ``season_status``, ``opening_hours``, ``average_snow_depth_cm``, ``facilities``, ``parking_spaces``, ``accommodation_beds``, ``day_pass_price``, ``season_pass_price``, ``rental_shop``, ``ski_school``, ``currency``, ``rating``, ``reviews_count``, ``mountain_rescue_team``, ``first_aid_clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Resort |
        """
        region = region or random.choice(self.REGIONS)
        name = name or random.choice(self.RESORT_NAMES)
        base_elev = random.randint(1400, 2800)
        top_elev = base_elev + random.randint(300, 1500)
        return {
            "resort_id": f"skr_{secrets.token_hex(4)}",
            "resort_code": f"SR-{random.randint(100, 999)}",
            "name": name,
            "region": region,
            "country": random.choice(["Saudi Arabia", "Switzerland", "Austria", "France", "Italy", "USA", "Canada", "Chile", "Japan"]),
            "nearest_city": random.choice(self.CITIES),
            "address": f"{random.choice(['Mountain Road', 'Summit Access Road', 'Valley Road'])}, {region}",
            "latitude": round(random.uniform(-45, 60), 4),
            "longitude": round(random.uniform(-120, 100), 4),
            "base_elevation_m": base_elev,
            "top_elevation_m": top_elev,
            "vertical_drop_m": top_elev - base_elev,
            "skiable_area_hectares": round(random.uniform(15, 450), 1),
            "longest_run_km": round(random.uniform(1.2, 14), 1),
            "slopes_count": random.randint(5, 120),
            "lifts_count": random.randint(2, 35),
            "beginner_slopes": random.randint(1, 20),
            "intermediate_slopes": random.randint(1, 35),
            "advanced_slopes": random.randint(1, 25),
            "freeride_zones": random.randint(0, 6),
            "snowmaking_cannons": random.randint(0, 120),
            "terrain_park": random.choice([True, True, False]),
            "night_skiing": random.choice([False, False, True]),
            "season_start_month": random.choice(["November", "December", "January"]),
            "season_end_month": random.choice(["February", "March", "April"]),
            "season_status": random.choice(["open", "open", "pre_season", "peak_season", "late_season", "closed"]),
            "opening_hours": random.choice(["08:30-16:30", "09:00-17:00", "08:00-20:00", "09:00-21:00"]),
            "average_snow_depth_cm": random.randint(20, 220),
            "facilities": random.sample(["Ski School", "Equipment Rental", "Ski Shop", "Cafe", "Restaurant", "Spa", "Kids Area", "Parking", "Shuttle", "Lockers", "First Aid", "Mountain Rescue", "Terrain Park", "Snowmobile Tours"], k=random.randint(4, 10)),
            "parking_spaces": random.randint(100, 5000),
            "accommodation_beds": random.randint(0, 8000),
            "day_pass_price": round(random.uniform(120, 520), 2),
            "season_pass_price": round(random.uniform(1800, 9500), 2),
            "rental_shop": random.choice([True, True, False]),
            "ski_school": random.choice([True, True, False]),
            "currency": random.choice(["SAR", "CHF", "EUR", "USD"]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(20, 5000),
            "mountain_rescue_team": True,
            "first_aid_clinic": random.choice([True, True, False]),
            "status": status or random.choice(["open", "open", "open", "partial", "season_closed", "maintenance", "closed"]),
            "notes": random.choice(["", "Great snow conditions", "New gondola opened", "High winds on summit", "Terrain park expansion", "Early season snowmaking"]),
        }

    @keyword("Generate Ski Slope")
    def generate_ski_slope(self, resort=None, difficulty=None, status=None):
        """Generates a ski slope with difficulty, length, vertical drop, grooming, lighting and status.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``difficulty`` (default ``None``): Optional difficulty value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``slope_id``, ``slope_code``, ``name``, ``resort_id``, ``resort_name``, ``region``, ``difficulty``, ``slope_type``, ``length_m``, ``length_km``, ``vertical_drop_m``, ``bottom_elevation_m``, ``top_elevation_m``, ``average_gradient_percent``, ``max_gradient_percent``, ``average_width_m``, ``surface``, ``groomed``, ``groomed_nightly``, ``snowmaking``, ``lighted``, ``mountain_rescue_access``, ``opening_hours``, ``connected_lifts``, ``estimated_run_minutes``, ``capacity_skiers_per_hour``, ``hazard_notes``, ``snow_depth_cm``, ``condition``, ``difficulty_rating``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Slope |
        """
        resort = resort or self.generate_ski_resort()
        difficulty = difficulty or random.choice(self.SLOPE_DIFFICULTIES)
        if difficulty not in self.SLOPE_DIFFICULTIES:
            difficulty = "Blue"
        length = round(random.uniform(0.3, 12.0), 1)
        top_elevation = max(1450, int(resort.get("top_elevation_m", 2500) or 2500))
        base = random.randint(1400, top_elevation - 50)
        drop = random.randint(30, 750)
        return {
            "slope_id": f"sks_{secrets.token_hex(4)}",
            "slope_code": f"SL-{random.randint(100, 999)}",
            "name": random.choice(self.SLOPE_NAMES),
            "resort_id": resort.get("resort_id"),
            "resort_name": resort.get("name"),
            "region": resort.get("region"),
            "difficulty": difficulty,
            "slope_type": random.choice(["Piste", "Freeride", "Terrain Park", "Boardercross", "Race Slope", "Family Run", "Glade", "Backcountry Access"]),
            "length_m": int(length * 1000),
            "length_km": length,
            "vertical_drop_m": drop,
            "bottom_elevation_m": base,
            "top_elevation_m": base + drop,
            "average_gradient_percent": round(random.uniform(8, 38), 1),
            "max_gradient_percent": round(random.uniform(15, 55), 1),
            "average_width_m": round(random.uniform(8, 60), 1),
            "surface": random.choice(["Snow", "Packed Snow", "Ice", "Powder", "Groomed Snow", "Slush"]),
            "groomed": random.choice([True, True, False]),
            "groomed_nightly": random.choice([True, True, False]),
            "snowmaking": random.choice([True, True, False]),
            "lighted": random.choice([False, False, True]),
            "mountain_rescue_access": random.choice([True, True, False]),
            "opening_hours": resort.get("opening_hours", "09:00-17:00"),
            "connected_lifts": random.sample(self.LIFT_NAMES, k=random.randint(1, 3)),
            "estimated_run_minutes": random.randint(2, 35),
            "capacity_skiers_per_hour": random.randint(80, 1500),
            "hazard_notes": random.sample(["None", "None", "Icy patches", "Rocks near edges", "Narrow section", "Steep roll-over", "Busy merge area"], k=random.randint(1, 2)),
            "snow_depth_cm": random.randint(15, 180),
            "condition": random.choice(self.SNOW_CONDITIONS),
            "difficulty_rating": round(random.uniform(1, 10), 1),
            "status": status or random.choice(["open", "open", "open", "open", "partial", "closed", "closed_for_grooming", "closed_for_race"]),
            "notes": random.choice(["", "Best in morning", "Groomed nightly", "Avoid on windy days", "Popular with families", "Race training in use"]),
        }

    @keyword("Generate Ski Lift")
    def generate_ski_lift(self, resort=None, lift_type=None, capacity_per_hour=None, status=None):
        """Generates a ski lift with type, capacity, ride time, stations, safety and status.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``lift_type`` (default ``None``): Optional lift type override; a realistic value is chosen when omitted.
        - ``capacity_per_hour`` (default ``None``): Optional capacity per hour value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lift_id``, ``lift_code``, ``name``, ``resort_id``, ``resort_name``, ``lift_type``, ``manufacturer``, ``year_built``, ``capacity_per_hour``, ``number_of_carriers``, ``seats_per_carrier``, ``ride_time_minutes``, ``length_m``, ``vertical_rise_m``, ``bottom_station``, ``top_station``, ``cabin_fleet``, ``heated_seats``, ``bubble_cover``, ``night_operation``, ``wheelchair_accessible``, ``safety_certificate_valid``, ``last_inspection_date``, ``next_inspection_due``, ``maintenance_contract``, ``emergency_brake_test``, ``evacuation_plan_ready``, ``operating_hours``, ``queue_time_minutes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Lift |
        """
        resort = resort or self.generate_ski_resort()
        lift_type = lift_type or random.choice(self.LIFT_TYPES)
        if lift_type not in self.LIFT_TYPES:
            lift_type = "Chairlift"
        capacity = int(capacity_per_hour) if capacity_per_hour is not None else random.choice([400, 800, 1200, 1800, 2400, 3200, 4500])
        return {
            "lift_id": f"skl_{secrets.token_hex(4)}",
            "lift_code": f"LF-{random.randint(100, 999)}",
            "name": random.choice(self.LIFT_NAMES),
            "resort_id": resort.get("resort_id"),
            "resort_name": resort.get("name"),
            "lift_type": lift_type,
            "manufacturer": random.choice(["Doppelmayr", "Leitner", "Poma", "Garaventa", "Skytrac", "Tatralift", "Local Manufacturer"]),
            "year_built": random.randint(1995, 2025),
            "capacity_per_hour": capacity,
            "number_of_carriers": max(4, int(capacity / random.uniform(60, 120))),
            "seats_per_carrier": random.choice([1, 2, 4, 6, 8, 10, 16, 80]),
            "ride_time_minutes": random.randint(2, 18),
            "length_m": random.randint(200, 4500),
            "vertical_rise_m": random.randint(40, 800),
            "bottom_station": random.choice(["Base Village", "Mid Station", "Beginner Area", "West Base", "East Base", "Valley Station"]),
            "top_station": random.choice(["Summit", "Ridge", "Mid Mountain", "Glacier", "North Peak", "Top Station"]),
            "cabin_fleet": random.randint(0, 120) if lift_type in ("Gondola", "Cable Car", "Funicular") else 0,
            "heated_seats": random.choice([False, False, True]),
            "bubble_cover": "Bubble" in lift_type or random.choice([False, False, True]),
            "night_operation": random.choice([False, False, True]),
            "wheelchair_accessible": lift_type in ("Gondola", "Funicular") and random.choice([True, True, False]),
            "safety_certificate_valid": random.choice([True, True, True, False]),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(5, 120))).isoformat(),
            "next_inspection_due": (date.today() + timedelta(days=random.randint(5, 180))).isoformat(),
            "maintenance_contract": random.choice(["Manufacturer", "In-house", "Third-party", "None"]),
            "emergency_brake_test": random.choice([True, True, False]),
            "evacuation_plan_ready": random.choice([True, True, False]),
            "operating_hours": resort.get("opening_hours", "09:00-17:00"),
            "queue_time_minutes": random.choice([0, 2, 5, 8, 12, 20, 30]),
            "status": status or random.choice(["operational", "operational", "operational", "operational", "on_hold", "maintenance", "closed", "closed_weather"]),
            "notes": random.choice(["", "New carrier seats", "Scheduled maintenance tomorrow", "High wind hold possible", "Priority loading for lessons"]),
        }

    @keyword("Generate Ski Lift Ticket")
    def generate_ski_lift_ticket(self, resort=None, ticket_type=None, days=None, price=None, status=None):
        """Generates a ski lift ticket with type, validity, pricing, insurance, QR and status.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``resort_id``, ``resort_name``, ``region``, ``ticket_type``, ``holder_name``, ``holder_email``, ``holder_phone``, ``skier_level``, ``days``, ``valid_from``, ``valid_to``, ``valid_hours``, ``price``, ``tax``, ``insurance``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``purchase_channel``, ``qr_code``, ``rfid_card``, ``rfid_number``, ``includes_equipment_rental``, ``includes_lesson``, ``includes_spa``, ``night_skiing``, ``family_members``, ``blackout_dates``, ``purchase_date``, ``activated``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Lift Ticket |
        """
        resort = resort or self.generate_ski_resort()
        ticket_type = ticket_type or random.choice(self.TICKET_TYPES)
        if ticket_type not in self.TICKET_TYPES:
            ticket_type = "Day Pass"
        days = int(days) if days is not None else (random.randint(1, 7) if "Multi-Day" in ticket_type or "Season" in ticket_type else 1)
        base_price = float(price) if price is not None else float(resort.get("day_pass_price", 250))
        multiplier = {"Day Pass": 1.0, "Half-Day Pass": 0.65, "Multi-Day Pass": 0.9 * max(1, days), "Season Pass": 12.0, "Beginner Package": 1.4, "Family Pass": 2.8, "Night Skiing Pass": 0.55, "Ski + Spa Pass": 1.8}.get(ticket_type, 1.0)
        price_value = round(base_price * multiplier * random.uniform(0.95, 1.1), 2)
        tax = round(price_value * 0.15, 2)
        insurance = round(price_value * 0.04, 2) if random.choice([True, False]) else 0.0
        total = round(price_value + tax + insurance, 2)
        start = date.today() + timedelta(days=random.choice([0, 0, 1, 2, 5, 10]))
        end = start + timedelta(days=max(0, days - 1))
        ticket_number = f"SKT-{random.randint(100000000, 999999999)}"
        return {
            "ticket_id": f"skt_{secrets.token_hex(5)}",
            "ticket_number": ticket_number,
            "resort_id": resort.get("resort_id"),
            "resort_name": resort.get("name"),
            "region": resort.get("region"),
            "ticket_type": ticket_type,
            "holder_name": self._person(),
            "holder_email": f"skier_{secrets.token_hex(3)}@example.com",
            "holder_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "skier_level": random.choice(self.LESSON_LEVELS),
            "days": days,
            "valid_from": start.isoformat(),
            "valid_to": end.isoformat(),
            "valid_hours": random.choice(["Full Day", "09:00-16:30", "08:30-17:00", "12:00-21:00", "Season"]),
            "price": price_value,
            "tax": tax,
            "insurance": insurance,
            "total": total,
            "currency": resort.get("currency", "SAR"),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "purchase_channel": random.choice(["Online", "Ticket Office", "Hotel Desk", "Travel Agency", "Group Sales", "Season Renewal"]),
            "qr_code": f"SKQR-{secrets.token_hex(5).upper()}",
            "rfid_card": random.choice([True, True, False]),
            "rfid_number": f"RFID-{random.randint(10000000, 99999999)}",
            "includes_equipment_rental": ticket_type in ("Beginner Package", "Ski + Spa Pass") or random.choice([False, False, True]),
            "includes_lesson": ticket_type == "Beginner Package" or random.choice([False, False, True]),
            "includes_spa": ticket_type == "Ski + Spa Pass",
            "night_skiing": ticket_type == "Night Skiing Pass",
            "family_members": random.randint(2, 6) if ticket_type == "Family Pass" else 1,
            "blackout_dates": random.sample(["Christmas", "New Year", "Mid-term Break", "Presidents Week"], k=random.randint(0, 2)) if "Season" in ticket_type else [],
            "purchase_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "activated": random.choice([False, True]),
            "status": status or random.choice(["issued", "issued", "active", "used", "expired", "cancelled", "refunded"]),
            "notes": random.choice(["", "Collect at ticket office", "ID required for season pass", "Non-refundable", "Includes beginner area only"]),
        }

    @keyword("Generate Ski Equipment Rental")
    def generate_ski_equipment_rental(self, resort=None, skier_name=None, equipment_type=None, days=None, status=None):
        """Generates a ski equipment rental with items, sizes, days, rates, deposit and status.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``skier_name`` (default ``None``): Optional skier name override; a realistic value is chosen when omitted.
        - ``equipment_type`` (default ``None``): Optional equipment type override.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``resort_id``, ``resort_name``, ``rental_shop``, ``skier_name``, ``skier_phone``, ``skier_age``, ``skier_level``, ``height_cm``, ``weight_kg``, ``boot_size_eu``, ``equipment_type``, ``items``, ``items_count``, ``skis_length_cm``, ``snowboard_length_cm``, ``helmet_size``, ``days``, ``pickup_date``, ``pickup_time``, ``return_date``, ``return_time``, ``daily_rate``, ``rental_fee``, ``deposit``, ``deposit_paid``, ``insurance_included``, ``damage_waiver``, ``currency``, ``payment_method``, ``payment_status``, ``equipment_condition_out``, ``equipment_condition_in``, ``late_return_hours``, ``late_fee``, ``damage_fee``, ``helmet_included``, ``skier_signature``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Equipment Rental |
        """
        resort = resort or self.generate_ski_resort()
        skier_name = skier_name or self._person()
        equipment_type = equipment_type or random.choice(self.EQUIPMENT_TYPES)
        if equipment_type not in self.EQUIPMENT_TYPES:
            equipment_type = "Full Package"
        days = int(days) if days is not None else random.choice([1, 1, 2, 3, 5, 7])
        pickup = date.today() + timedelta(days=random.choice([0, 0, 1, 2, 5]))
        items = ["Alpine Skis", "Ski Boots", "Helmet", "Ski Poles"] if equipment_type == "Full Package" else [equipment_type]
        rate = round(random.uniform(60, 390), 2) * len(items)
        rental_fee = round(rate * days, 2)
        deposit = round(random.uniform(100, 1200), 2)
        return {
            "rental_id": f"skrnt_{secrets.token_hex(5)}",
            "rental_number": f"RNT-{pickup.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "resort_id": resort.get("resort_id"),
            "resort_name": resort.get("name"),
            "rental_shop": random.choice(["Base Rental Shop", "Summit Sports", "Village Ski Rentals", "North Face Outfitters", "Mountain Gear"]),
            "skier_name": skier_name,
            "skier_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "skier_age": random.randint(5, 68),
            "skier_level": random.choice(self.LESSON_LEVELS),
            "height_cm": random.randint(110, 200),
            "weight_kg": random.randint(20, 125),
            "boot_size_eu": random.choice([36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48]),
            "equipment_type": equipment_type,
            "items": items,
            "items_count": len(items),
            "skis_length_cm": random.choice([130, 140, 150, 160, 165, 170, 175, 180, 185]) if any("Ski" in item for item in items) else None,
            "snowboard_length_cm": random.choice([140, 145, 150, 155, 158, 162]) if "Snowboard" in equipment_type else None,
            "helmet_size": random.choice(["S", "M", "L", "XL"]) if "Helmet" in items else None,
            "days": days,
            "pickup_date": pickup.isoformat(),
            "pickup_time": random.choice(["07:30", "08:00", "08:30", "09:00", "10:00", "11:00"]),
            "return_date": (pickup + timedelta(days=days)).isoformat(),
            "return_time": random.choice(["15:00", "16:00", "16:30", "17:00", "18:00"]),
            "daily_rate": round(rate / max(1, days), 2),
            "rental_fee": rental_fee,
            "deposit": deposit,
            "deposit_paid": random.choice([True, True, False]),
            "insurance_included": random.choice([True, False]),
            "damage_waiver": random.choice([True, False]),
            "currency": resort.get("currency", "SAR"),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "pending", "refunded"]),
            "equipment_condition_out": random.choice(["excellent", "good", "good", "fair"]),
            "equipment_condition_in": random.choice([None, "excellent", "good", "scratched", "damaged"]),
            "late_return_hours": random.choice([0, 0, 0, 1, 2, 4]) if random.random() < 0.12 else 0,
            "late_fee": 0.0,
            "damage_fee": round(random.uniform(0, 400), 2) if random.random() < 0.08 else 0.0,
            "helmet_included": "Helmet" in items,
            "skier_signature": random.choice([True, True, False]),
            "status": status or random.choice(["reserved", "reserved", "picked_up", "out", "returned", "returned", "overdue", "cancelled"]),
            "notes": random.choice(["", "Prefer wider skis", "Beginner package", "Return by 5 PM", "Boot fitting required", "Equipment reserved for group"]),
        }

    @keyword("Generate Ski Lesson")
    def generate_ski_lesson(self, resort=None, instructor_name=None, level=None, days_from_now=None, status=None):
        """Generates a ski lesson booking with level, instructor, duration, meeting point, price and status.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``instructor_name`` (default ``None``): Optional instructor name override; a realistic value is chosen when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lesson_id``, ``lesson_number``, ``resort_id``, ``resort_name``, ``lesson_type``, ``level``, ``student_name``, ``student_age``, ``student_phone``, ``participants_count``, ``participant_names``, ``instructor_name``, ``instructor_certification``, ``instructor_languages``, ``lesson_date``, ``start_time``, ``duration_minutes``, ``meeting_point``, ``slope_used``, ``focus``, ``equipment_rental_included``, ``lift_ticket_included``, ``helmet_required``, ``ability_assessment``, ``price``, ``currency``, ``payment_method``, ``payment_status``, ``cancellation_policy_hours``, ``instructor_notes``, ``booked_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Lesson |
        """
        resort = resort or self.generate_ski_resort()
        instructor_name = instructor_name or self._person()
        level = level or random.choice(self.LESSON_LEVELS)
        if level not in self.LESSON_LEVELS:
            level = "Beginner"
        lesson_type = random.choice(self.LESSON_TYPES)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7]))
        duration = random.choice([60, 90, 120, 180, 240, 300])
        price = round((duration / 60.0) * random.uniform(120, 380) * (1.8 if "Private" in lesson_type else 1.0), 2)
        participants = random.randint(1, 2) if "Private" in lesson_type else random.randint(3, 8)
        return {
            "lesson_id": f"skls_{secrets.token_hex(5)}",
            "lesson_number": f"LSN-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "resort_id": resort.get("resort_id"),
            "resort_name": resort.get("name"),
            "lesson_type": lesson_type,
            "level": level,
            "student_name": self._person(),
            "student_age": random.randint(4, 70),
            "student_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "participants_count": participants,
            "participant_names": [self._person() for _ in range(participants)],
            "instructor_name": instructor_name,
            "instructor_certification": random.choice(["PSIA Level 1", "PSIA Level 2", "PSIA Level 3", "CSIA Level 2", "National Ski Instructor", "BASI Level 2"]),
            "instructor_languages": random.sample(["Arabic", "English", "French", "German"], k=random.randint(1, 2)),
            "lesson_date": day.isoformat(),
            "start_time": random.choice(["08:30", "09:00", "09:30", "10:00", "10:30", "12:00", "13:00", "14:00", "15:00"]),
            "duration_minutes": duration,
            "meeting_point": random.choice(["Ski School Meeting Area", "Beginner Slope Magic Carpet", "Village Base Flag", "Summit Ticket Office", "Kids Snow Garden", "Rental Shop Front"]),
            "slope_used": random.choice(["Family Hill", "Beginner Area", "Eagle Run", "Panic Hill", "Panorama", "Training Slope"]),
            "focus": random.sample(["Balance", "Stopping", "Turning", "Parallel turns", "Carving", "Snowplough", "Chairlift riding", "Terrain park basics", "Moguls", "Powder skiing", "Safety rules"], k=random.randint(2, 4)),
            "equipment_rental_included": random.choice([True, False]),
            "lift_ticket_included": random.choice([True, False]),
            "helmet_required": random.choice([True, True, False]),
            "ability_assessment": random.choice(["Never skied", "Can stop", "Linking turns", "Comfortable on blue runs", "Advanced on red runs", "Expert"]),
            "price": price,
            "currency": resort.get("currency", "SAR"),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Hotel Desk"]),
            "payment_status": random.choice(["paid", "paid", "pending", "refunded"]),
            "cancellation_policy_hours": random.choice([24, 48]),
            "instructor_notes": random.choice(["", "Needs extra confidence on turns", "Ready for parallel turns", "Great progress", "Nervous on lifts", "Suggest follow-up private lesson"]),
            "booked_at": self._iso(self._now() - timedelta(days=random.randint(0, 20))),
            "status": status or random.choice(["booked", "booked", "confirmed", "confirmed", "completed", "completed", "cancelled", "no_show", "rescheduled"]),
            "notes": random.choice(["", "Bring gloves", "Student has own boots", "Meet 15 minutes early", "Group of beginners", "Private lesson requested"]),
        }

    @keyword("Generate Ski Snow Report")
    def generate_ski_snow_report(self, resort=None, report_date=None):
        """Generates a daily snow report with depth, fresh snow, groomed runs, lifts and conditions.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``resort_id``, ``resort_name``, ``region``, ``report_date``, ``report_time``, ``weather``, ``temperature_base_c``, ``temperature_top_c``, ``wind_speed_knots``, ``visibility_km``, ``fresh_snow_24h_cm``, ``fresh_snow_48h_cm``, ``fresh_snow_7d_cm``, ``base_depth_cm``, ``top_depth_cm``, ``season_total_cm``, ``surface_condition``, ``snow_quality``, ``slopes_open``, ``slopes_total``, ``slopes_groomed``, ``lifts_open``, ``lifts_total``, ``terrain_parks_open``, ``night_skiing_open``, ``open_percent``, ``lift_open_percent``, ``avalanche_danger``, ``avalanche_danger_level``, ``grooming_completed``, ``snowmaking_active``, ``recommended_slopes``, ``closed_slopes``, ``mountain_rescue_alerts``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Snow Report |
        """
        resort = resort or self.generate_ski_resort()
        day = date.fromisoformat(str(report_date)[:10]) if report_date else date.today()
        base_depth = random.randint(15, 180)
        top_depth = base_depth + random.randint(10, 120)
        slopes_open = random.randint(0, int(resort.get("slopes_count", 20)))
        lifts_open = random.randint(0, int(resort.get("lifts_count", 6)))
        total_slopes = max(1, int(resort.get("slopes_count", 20)))
        total_lifts = max(1, int(resort.get("lifts_count", 6)))
        return {
            "report_id": f"sksr_{secrets.token_hex(5)}",
            "report_number": f"SNOW-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "resort_id": resort.get("resort_id"),
            "resort_name": resort.get("name"),
            "region": resort.get("region"),
            "report_date": day.isoformat(),
            "report_time": random.choice(["06:00", "07:00", "08:00", "12:00", "16:00"]),
            "weather": random.choice(["Sunny", "Partly Cloudy", "Overcast", "Snowing", "High Winds", "Foggy"]),
            "temperature_base_c": round(random.uniform(-18, 4), 1),
            "temperature_top_c": round(random.uniform(-26, -2), 1),
            "wind_speed_knots": round(random.uniform(0, 40), 1),
            "visibility_km": round(random.uniform(0.5, 30), 1),
            "fresh_snow_24h_cm": random.randint(0, 45),
            "fresh_snow_48h_cm": random.randint(0, 70),
            "fresh_snow_7d_cm": random.randint(0, 140),
            "base_depth_cm": base_depth,
            "top_depth_cm": top_depth,
            "season_total_cm": random.randint(30, 900),
            "surface_condition": random.choice(self.SNOW_CONDITIONS),
            "snow_quality": random.choice(["Powder", "Packed Powder", "Groomed", "Hard Packed", "Icy", "Spring Snow", "Wet"]),
            "slopes_open": slopes_open,
            "slopes_total": total_slopes,
            "slopes_groomed": random.randint(0, slopes_open),
            "lifts_open": lifts_open,
            "lifts_total": total_lifts,
            "terrain_parks_open": random.choice([True, False]),
            "night_skiing_open": random.choice([False, True]),
            "open_percent": round(slopes_open * 100.0 / total_slopes, 1),
            "lift_open_percent": round(lifts_open * 100.0 / total_lifts, 1),
            "avalanche_danger": random.choice(["Low", "Low", "Moderate", "Considerable", "High"]),
            "avalanche_danger_level": random.randint(1, 4) if random.random() < 0.85 else 5,
            "grooming_completed": random.choice([True, True, False]),
            "snowmaking_active": random.choice([True, False]),
            "recommended_slopes": random.sample(self.SLOPE_NAMES, k=random.randint(1, 4)),
            "closed_slopes": random.sample(self.SLOPE_NAMES, k=random.randint(0, 2)),
            "mountain_rescue_alerts": random.sample(["None", "None", "Closure on North Face", "Avalanche control work", "High wind on Summit Lift", "Icy conditions on Eagle Run"], k=1),
            "status": random.choice(["published", "published", "published", "morning_update", "afternoon_update", "draft"]),
            "notes": random.choice(["", "Excellent powder day", "Grooming completed overnight", "Watch for icy patches", "Snowmaking in progress", "Limited visibility on summit"]),
        }

    @keyword("Generate Ski Incident")
    def generate_ski_incident(self, resort=None, slope=None, severity=None, status=None):
        """Generates a ski incident report with type, location, injury, response, patrol actions and status.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``slope`` (default ``None``): Optional slope value; the default or a generated value is used when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``incident_number``, ``resort_id``, ``resort_name``, ``slope_id``, ``slope_name``, ``slope_difficulty``, ``lift_name``, ``incident_datetime``, ``incident_location``, ``incident_type``, ``severity``, ``description``, ``person_name``, ``person_age``, ``person_gender``, ``person_role``, ``equipment_involved``, ``helmet_worn``, ``injured``, ``injury_type``, ``injury_body_part``, ``first_aid_provided``, ``patrol_response_time_minutes``, ``ambulance_called``, ``hospital_transfer``, ``witnesses_count``, ``witness_names``, ``slope_closed``, ``lift_stopped``, ``equipment_seized``, ``insurance_claim_expected``, ``patrol_lead``, ``patrol_vehicle``, ``report_filed``, ``report_time``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Incident |
        """
        resort = resort or self.generate_ski_resort()
        slope = slope or self.generate_ski_slope(resort=resort)
        severity = severity or random.choice(["minor", "minor", "minor", "moderate", "major", "critical"])
        if severity not in ("minor", "moderate", "major", "critical"):
            severity = "minor"
        happened = self._now() - timedelta(hours=random.randint(1, 120))
        injured = random.choice([True, True, False])
        return {
            "incident_id": f"skinc_{secrets.token_hex(5)}",
            "incident_number": f"INC-{happened.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "resort_id": resort.get("resort_id"),
            "resort_name": resort.get("name"),
            "slope_id": slope.get("slope_id"),
            "slope_name": slope.get("name"),
            "slope_difficulty": slope.get("difficulty"),
            "lift_name": random.choice([None, None, random.choice(self.LIFT_NAMES)]),
            "incident_datetime": self._iso(happened),
            "incident_location": random.choice(["Upper slope", "Mid station", "Near lift loading area", "Terrain park jump", "Tree line", "Beginner area", "Cat track", "Base area"]),
            "incident_type": random.choice(self.INCIDENT_TYPES),
            "severity": severity,
            "description": random.choice(["Skier fell while turning on steep section.", "Collision between two snowboarders.", "Guest slipped near lift queue.", "Skier reported pain in right knee.", "Snowboard binding broke during run.", "Child separated from parents on slope.", "Chairlift stopped due to wind sensor.", "Guest crossed closed boundary rope."]),
            "person_name": self._person(),
            "person_age": random.randint(6, 72),
            "person_gender": random.choice(["male", "female"]),
            "person_role": random.choice(["Skier", "Snowboarder", "Ski School Student", "Instructor", "Resort Employee", "Visitor"]),
            "equipment_involved": random.choice(["Skis", "Snowboard", "Ski Boots", "Helmet", "Poles", "None"]),
            "helmet_worn": random.choice([True, True, False]),
            "injured": injured,
            "injury_type": random.choice(["None", "None", "Sprain", "Contusion", "Fracture", "Head injury", "Knee injury", "Shoulder injury", "Hypothermia"]) if not injured or random.random() < 0.9 else "Multiple injuries",
            "injury_body_part": random.choice(["None", "Knee", "Wrist", "Shoulder", "Head", "Ankle", "Back", "Leg"]),
            "first_aid_provided": random.choice([True, True, False]) if injured else random.choice([True, False]),
            "patrol_response_time_minutes": random.randint(1, 15),
            "ambulance_called": severity in ("major", "critical") and random.choice([True, False]),
            "hospital_transfer": severity == "critical" and random.choice([True, False]),
            "witnesses_count": random.randint(0, 8),
            "witness_names": [self._person() for _ in range(random.randint(0, 3))],
            "slope_closed": random.choice([False, False, True]),
            "lift_stopped": bool(random.choice([False, False, True])),
            "equipment_seized": random.choice([False, False, False, True]),
            "insurance_claim_expected": injured and random.choice([True, False]),
            "patrol_lead": self._person(),
            "patrol_vehicle": random.choice(["Sled 1", "Sled 2", "Snowmobile 1", "Snowmobile 2", "Ambulance", "On foot"]),
            "report_filed": random.choice([True, True, False]),
            "report_time": self._iso(happened + timedelta(minutes=random.randint(15, 120))),
            "photos_count": random.randint(0, 8),
            "status": status or random.choice(["reported", "reported", "under_review", "patrol_follow_up", "hospital_notified", "closed", "closed", "escalated"]),
            "notes": random.choice(["", "Slope marked with warning signs", "Witness statements collected", "Guest advised to seek medical care", "Equipment inspected", "Safety team reviewing location"]),
        }
