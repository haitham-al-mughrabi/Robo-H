import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PaintballDataGenerator:
    """
    Robot Framework library for paintball test data: fields, teams, players,
    bookings, matches, equipment rentals, tournaments and memberships.

    Examples:
    | ${field}= | Generate Paintball Field | city=Riyadh |
    | ${team}= | Generate Paintball Team | field=${field} |
    | ${booking}= | Generate Paintball Booking | field=${field} | team=${team} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    FIELD_TYPES = ["Woodsball Field", "Speedball Field", "Scenario Field", "Urban Field", "CQB Field", "Capture the Flag Field", "Hybrid Field", "Airball Field", "Jungle Field", "Desert Field"]
    GAME_MODES = ["Capture the Flag", "Team Deathmatch", "Attack & Defend", "VIP Escort", "Domination", "Last Team Standing", "Scenario Game", "President", "Payload", "Speedball Match"]
    TEAM_NAMES = ["Red Raiders", "Blue Storm", "Green Berets", "Desert Wolves", "Blackout Squad", "Camo Kings", "Sniper Elite", "Bandit Crew", "Alpha Paint", "Rogue Squad"]
    EQUIPMENT_ITEMS = ["Paintball Marker", "Mask/Goggles", "CO2 Tank", "Hopper", "Pod Pack", "Paintballs (500)", "Paintballs (2000)", "Refill CO2", "Jersey", "Gloves", "Barrel Squeegee", "Vest"]
    MARKER_BRANDS = ["Tippmann", "Planet Eclipse", "Empire", "Dye", "Spyder", "BT", "Shocker", "Luxe"]
    SKILL_LEVELS = ["Beginner", "Beginner", "Intermediate", "Advanced", "Pro", "Scenario Player"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "briefing", "playing", "completed", "completed", "cancelled", "no_show"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    FIELD_NAMES = ["Desert Paintball Park", "Battle Zone Paintball", "Red Sands Paintball", "Combat Field", "Camo Park", "The Paintball Ranch", "Urban Strike Paintball", "Gulf Paintball Arena"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PaintballDataGenerator.FIRST_NAMES)} {random.choice(PaintballDataGenerator.LAST_NAMES)}"

    @keyword("Get Paintball Field Types")
    def get_paintball_field_types(self):
        """Returns supported paintball field types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Paintball Field Types |
        """
        return list(self.FIELD_TYPES)

    @keyword("Get Paintball Game Modes")
    def get_paintball_game_modes(self):
        """Returns supported paintball game modes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Paintball Game Modes |
        """
        return list(self.GAME_MODES)

    @keyword("Generate Paintball Field")
    def generate_paintball_field(self, name=None, city=None, status=None):
        """Generates a paintball field with zones, game modes, equipment, pricing, facilities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``field_id``, ``field_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``opened_year``, ``area_sqm``, ``field_types``, ``fields_count``, ``main_fields``, ``game_modes``, ``player_capacity``, ``referees_count``, ``safety_briefing_area``, ``marker_count``, ``marker_brands``, ``masks_count``, ``tanks_count``, ``air_station``, ``co2_filling_on_site``, ``paintballs_in_stock``, ``paintball_brands``, ``paintball_price_500``, ``marker_rental_price``, ``all_inclusive_package_price``, ``camera_rental``, ``paint_grenades_allowed``, ``smoke_grenades_allowed``, ``night_games``, ``glow_ball``, ``shooting_range``, ``speedball_course``, ``scenario_events``, ``beginners_welcome``, ``private_groups``, ``lockers``, ``changing_rooms``, ``showers``, ``cafe``, ``barbecue_area``, ``covered_picnic_area``, ``parking_spaces``, ``minimum_age``, ``waiver_required``, ``safety_gear_required``, ``currency``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``staff_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Paintball Field |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.FIELD_NAMES)} {city}"
        return {
            "field_id": f"pbfd_{secrets.token_hex(4)}",
            "field_code": f"PB-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Desert Road', 'Highway 40', 'King Fahd Road', 'Al Kharj Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@paintball.example.sa",
            "website": f"https://www.paintball_{secrets.token_hex(2)}.example.sa",
            "opened_year": random.randint(2008, 2024),
            "area_sqm": round(random.uniform(2000, 60000), 1),
            "field_types": random.sample(self.FIELD_TYPES, k=random.randint(3, 7)),
            "fields_count": random.randint(2, 10),
            "main_fields": random.sample(self.FIELD_TYPES, k=random.randint(2, 4)),
            "game_modes": random.sample(self.GAME_MODES, k=random.randint(5, 9)),
            "player_capacity": random.randint(20, 300),
            "referees_count": random.randint(3, 25),
            "safety_briefing_area": True,
            "marker_count": random.randint(10, 200),
            "marker_brands": random.sample(self.MARKER_BRANDS, k=random.randint(2, 4)),
            "masks_count": random.randint(20, 250),
            "tanks_count": random.randint(20, 200),
            "air_station": random.choice([True, True, False]),
            "co2_filling_on_site": random.choice([True, True, False]),
            "paintballs_in_stock": random.randint(5000, 150000),
            "paintball_brands": random.sample(["Dye", "Empire", "GI Sportz", "Valken", "Tippmann", "HK Army"], k=random.randint(2, 4)),
            "paintball_price_500": round(random.uniform(120, 220), 2),
            "marker_rental_price": round(random.uniform(80, 180), 2),
            "all_inclusive_package_price": round(random.uniform(180, 350), 2),
            "camera_rental": random.choice([False, False, True]),
            "paint_grenades_allowed": random.choice([False, False, True]),
            "smoke_grenades_allowed": random.choice([False, False, True]),
            "night_games": random.choice([False, False, True]),
            "glow_ball": random.choice([False, False, True]),
            "shooting_range": random.choice([True, True, False]),
            "speedball_course": random.choice([True, False]),
            "scenario_events": random.choice([True, True, False]),
            "beginners_welcome": random.choice([True, True, False]),
            "private_groups": random.choice([True, True, False]),
            "lockers": random.choice([True, True, False]),
            "changing_rooms": random.choice([True, True, False]),
            "showers": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "barbecue_area": random.choice([True, True, False]),
            "covered_picnic_area": random.choice([True, True, False]),
            "parking_spaces": random.randint(20, 300),
            "minimum_age": random.choice([10, 12, 14, 16]),
            "waiver_required": True,
            "safety_gear_required": True,
            "currency": "SAR",
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "staff_count": random.randint(5, 45),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2500),
            "opening_hours": random.choice(["08:00-20:00", "08:00-22:00", "09:00-23:00", "07:00-19:00", "09:00-21:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Large scenario fields", "Great for first-timers", "Speedball course available", "Corporate events popular", "BBQ area available", "Night games monthly"]),
        }

    @keyword("Generate Paintball Team")
    def generate_paintball_team(self, field=None, team_name=None, status=None):
        """Generates a paintball team with colors, captain, members, stats, division and status.

        Arguments:
        - ``field`` (default ``None``): Optional field value; the default or a generated value is used when omitted.
        - ``team_name`` (default ``None``): Optional team name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``team_id``, ``team_code``, ``team_name``, ``field_id``, ``field_name``, ``city``, ``team_color``, ``secondary_color``, ``motto``, ``captain_name``, ``captain_phone``, ``members_count``, ``members``, ``team_type``, ``average_age``, ``experience_level``, ``home_field``, ``preferred_game_mode``, ``games_played``, ``games_won``, ``win_rate_percent``, ``eliminations_total``, ``flags_captured``, ``league_division``, ``ranking``, ``championships_won``, ``coach_name``, ``own_markers``, ``own_masks``, ``practice_day``, ``practice_time``, ``team_jersey_color``, ``joined_date``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Paintball Team |
        """
        field = field or self.generate_paintball_field()
        team_name = team_name or random.choice(self.TEAM_NAMES)
        members = random.randint(3, 10)
        wins = random.randint(0, 100)
        games = wins + random.randint(0, 80)
        return {
            "team_id": f"pbtm_{secrets.token_hex(4)}",
            "team_code": f"PBT-{random.randint(1000, 9999)}",
            "team_name": team_name,
            "field_id": field.get("field_id"),
            "field_name": field.get("name"),
            "city": field.get("city"),
            "team_color": random.choice(["Red", "Blue", "Green", "Camo", "Black", "Yellow", "Orange", "Grey"]),
            "secondary_color": random.choice(["White", "Black", "Tan", "Grey"]),
            "motto": random.choice(["One shot, one hit", "No cover, no glory", "Paint is thicker than blood", "Outflank, outplay", "Hold the flag", "Always ready"]),
            "captain_name": self._person(),
            "captain_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "members_count": members,
            "members": [self._person() for _ in range(members)],
            "team_type": random.choice(["Friends", "Family", "Corporate", "League Team", "Scenario Team", "Birthday Group", "School"]),
            "average_age": random.randint(14, 42),
            "experience_level": random.choice(self.SKILL_LEVELS),
            "home_field": field.get("name"),
            "preferred_game_mode": random.choice(field.get("game_modes", self.GAME_MODES)),
            "games_played": games,
            "games_won": wins,
            "win_rate_percent": round(wins * 100.0 / max(1, games), 1),
            "eliminations_total": random.randint(50, 6000),
            "flags_captured": random.randint(0, 400),
            "league_division": random.choice(["Beginner", "Intermediate", "Advanced", "Open", "Scenario League", "Corporate League"]),
            "ranking": random.randint(1, 300),
            "championships_won": random.randint(0, 6),
            "coach_name": random.choice([None, None, self._person()]),
            "own_markers": random.choice([False, False, True]),
            "own_masks": random.choice([True, True, False]),
            "practice_day": random.choice(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]),
            "practice_time": random.choice(["08:00", "16:00", "17:00", "18:00", "19:00"]),
            "team_jersey_color": random.choice(["Red", "Blue", "Green", "Camo", "Black", "Orange"]),
            "joined_date": (date.today() - timedelta(days=random.randint(30, 1500))).isoformat(),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(0, 200),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "recruiting", "inactive"]),
            "notes": random.choice(["", "Tournament regulars", "Corporate team", "Loves scenario games", "Aggressive style", "Great teamwork", "New players welcome"]),
        }

    @keyword("Generate Paintball Player")
    def generate_paintball_player(self, name=None, skill_level=None, city=None, status=None):
        """Generates a paintball player with skill, stats, equipment preferences, contacts and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``skill_level`` (default ``None``): Optional skill level value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``skill_level``, ``play_style``, ``favorite_game_mode``, ``favorite_field_type``, ``marker_brand``, ``owns_own_marker``, ``owns_own_mask``, ``mask_color``, ``jersey_size``, ``glove_size``, ``games_played``, ``wins_count``, ``paintballs_shot``, ``hits_landed``, ``accuracy_percent``, ``eliminations``, ``times_hit``, ``flags_captured``, ``best_game_description``, ``fitness_level``, ``has_own_cleaning_kit``, ``team_id``, ``has_membership``, ``membership_tier``, ``preferred_day``, ``preferred_contact``, ``emergency_contact``, ``emergency_phone``, ``referral_source``, ``loyalty_points``, ``birthday``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Paintball Player |
        """
        name = name or self._person()
        skill_level = skill_level or random.choice(self.SKILL_LEVELS)
        if skill_level not in self.SKILL_LEVELS:
            skill_level = "Intermediate"
        city = city or random.choice(self.CITIES)
        age = random.randint(10, 62)
        return {
            "player_id": f"pbpl_{secrets.token_hex(4)}",
            "player_number": f"PB-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"player_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "skill_level": skill_level,
            "play_style": random.choice(["Aggressive front", "Mid player", "Back player", "Sniper", "Flanker", "Defensive", "Support"]),
            "favorite_game_mode": random.choice(self.GAME_MODES),
            "favorite_field_type": random.choice(self.FIELD_TYPES),
            "marker_brand": random.choice(self.MARKER_BRANDS),
            "owns_own_marker": random.choice([False, False, True]),
            "owns_own_mask": random.choice([False, True]),
            "mask_color": random.choice(["Black", "Grey", "Camo", "Red", "Blue"]),
            "jersey_size": random.choice(["S", "M", "L", "XL", "XXL"]),
            "glove_size": random.choice(["S", "M", "L", "XL"]),
            "games_played": random.randint(1, 350),
            "wins_count": random.randint(0, 200),
            "paintballs_shot": random.randint(500, 200000),
            "hits_landed": random.randint(50, 30000),
            "accuracy_percent": round(random.uniform(10, 45), 1),
            "eliminations": random.randint(10, 3000),
            "times_hit": random.randint(5, 2000),
            "flags_captured": random.randint(0, 150),
            "best_game_description": random.choice(["Solo flag capture", "5 eliminations in one round", "Defended base for 10 minutes", "MVP in tournament final", "Last player standing"]),
            "fitness_level": random.choice(["Casual", "Active", "Athletic", "Competitive"]),
            "has_own_cleaning_kit": random.choice([False, True]),
            "team_id": f"pbtm_{secrets.token_hex(3)}" if random.choice([False, True]) else None,
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(["Basic", "Silver", "Gold", "VIP", "Team"]) if random.choice([False, True]) else None,
            "preferred_day": random.choice(["Weekend", "Weekday", "Morning", "Afternoon", "Evening"]),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Corporate event", "School", "Tournament"]),
            "loyalty_points": random.randint(0, 4000),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "Aggressive rusher", "Great sniper", "First-timer", "Team captain", "Loves woodsball", "Scenario event regular"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Paintball Booking")
    def generate_paintball_booking(self, field=None, team=None, player=None, game_mode=None, days_from_now=None, status=None):
        """Generates a paintball booking with group, mode, schedule, package, pricing, payment and status.

        Arguments:
        - ``field`` (default ``None``): Optional field value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``game_mode`` (default ``None``): Optional game mode value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``field_id``, ``field_name``, ``city``, ``team_id``, ``team_name``, ``organizer_name``, ``organizer_phone``, ``game_mode``, ``booking_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_hours``, ``players_count``, ``min_age_in_group``, ``teams_count``, ``private_booking``, ``birthday_party``, ``corporate_event``, ``company_name``, ``field_assigned``, ``referees_assigned``, ``marker_rentals``, ``masks_provided``, ``paintballs_included``, ``extra_paintballs``, ``paintball_fee``, ``package_per_player``, ``subtotal``, ``extras``, ``extras_total``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``waivers_signed``, ``safety_briefing_completed``, ``checked_in``, ``checked_in_at``, ``games_played``, ``winning_team``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Paintball Booking |
        """
        field = field or self.generate_paintball_field()
        team = team or self.generate_paintball_team(field)
        player = player or self.generate_paintball_player(city=field.get("city"))
        game_mode = game_mode or random.choice(field.get("game_modes", self.GAME_MODES))
        if game_mode not in self.GAME_MODES:
            game_mode = "Capture the Flag"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(8, 19)
        players_count = random.randint(6, 40)
        hours = random.choice([2, 3, 4, 5, 6, 8])
        package_per_player = float(field.get("all_inclusive_package_price", 250))
        subtotal = round(package_per_player * players_count, 2)
        extra_paintballs = random.choice([0, 0, 0, 500, 1000, 2000])
        paintball_fee = round(extra_paintballs * 0.35, 2) if extra_paintballs else 0.0
        extras = []
        for desc, cost in random.sample([("BBQ meal", 85), ("Photographer", 500), ("Private referee", 350), ("Paint grenades pack", 200), ("Glow balls upgrade", 300), ("T-shirt", 60), ("Video highlights", 450)], k=random.randint(0, 3)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        discount = round((subtotal + paintball_fee + extras_total) * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal + paintball_fee + extras_total - discount) * 0.15, 2)
        total = round(subtotal + paintball_fee + extras_total - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"pbbk_{secrets.token_hex(5)}",
            "booking_reference": f"PBB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "field_id": field.get("field_id"),
            "field_name": field.get("name"),
            "city": field.get("city"),
            "team_id": team.get("team_id"),
            "team_name": team.get("team_name"),
            "organizer_name": player.get("name"),
            "organizer_phone": player.get("phone"),
            "game_mode": game_mode,
            "booking_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(hours=hours)),
            "duration_hours": hours,
            "players_count": players_count,
            "min_age_in_group": random.choice([10, 12, 14, 16, 18]),
            "teams_count": random.choice([2, 2, 2, 3, 4]),
            "private_booking": random.choice([False, False, True]),
            "birthday_party": random.choice([False, False, True]),
            "corporate_event": random.choice([False, False, True]),
            "company_name": random.choice([None, None, "Gulf Tech", "Saudi Retail Group", "Desert Logistics"]) if random.choice([False, True]) else None,
            "field_assigned": random.choice(field.get("main_fields", self.FIELD_TYPES)),
            "referees_assigned": random.randint(1, 6),
            "marker_rentals": players_count,
            "masks_provided": players_count,
            "paintballs_included": players_count * random.choice([100, 150, 200]),
            "extra_paintballs": extra_paintballs,
            "paintball_fee": paintball_fee,
            "package_per_player": package_per_player,
            "subtotal": subtotal,
            "extras": extras,
            "extras_total": extras_total,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "PAINT10", "GROUP15", "CORP20"]),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Bank Transfer", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Phone", "Website", "Walk-in", "App", "WhatsApp", "Corporate Booking"]),
            "waivers_signed": random.choice([True, True, True, False]),
            "safety_briefing_completed": random.choice([True, True, False]) if day <= date.today() else False,
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 40))) if day <= date.today() and random.choice([False, True]) else None,
            "games_played": random.randint(2, 10) if day < date.today() else 0,
            "winning_team": random.choice(self.TEAM_NAMES) if day < date.today() else None,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "notes": random.choice(["", "First time players", "Corporate group", "Birthday celebration", "Extra paintballs requested", "Private referee needed", "BBQ after games"]),
            "status": status or random.choice(self.BOOKING_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Paintball Match")
    def generate_paintball_match(self, booking=None, field=None, game_mode=None, status=None):
        """Generates a paintball match with teams, rounds, scores, stats, winner and status.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``field`` (default ``None``): Optional field value; the default or a generated value is used when omitted.
        - ``game_mode`` (default ``None``): Optional game mode value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``match_id``, ``match_code``, ``booking_id``, ``booking_reference``, ``field_id``, ``field_name``, ``city``, ``game_mode``, ``match_date``, ``start_time``, ``duration_minutes``, ``rounds_count``, ``team_a_name``, ``team_b_name``, ``team_a_score``, ``team_b_score``, ``winner_team``, ``draw``, ``team_a_players``, ``team_b_players``, ``team_a_eliminations``, ``team_b_eliminations``, ``team_a_flags``, ``team_b_flags``, ``paintballs_used``, ``first_elimination_team``, ``first_elimination_seconds``, ``longest_round_minutes``, ``shortest_round_minutes``, ``mvp_player_name``, ``mvp_team``, ``mvp_eliminations``, ``referee_name``, ``field_weather``, ``temperature_c``, ``safety_incidents``, ``incident_notes``, ``photos_taken``, ``video_url``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Paintball Match |
        """
        booking = booking or self.generate_paintball_booking()
        field = field or {"field_id": booking.get("field_id"), "name": booking.get("field_name"), "city": booking.get("city")}
        game_mode = game_mode or booking.get("game_mode", random.choice(self.GAME_MODES))
        rounds = random.randint(1, 5)
        team_a = random.choice(self.TEAM_NAMES)
        team_b = random.choice([t for t in self.TEAM_NAMES if t != team_a])
        score_a = random.randint(0, rounds)
        score_b = rounds - score_a if random.choice([True, False]) else max(0, rounds - score_a - 1)
        winner = team_a if score_a >= score_b else team_b
        return {
            "match_id": f"pbmt_{secrets.token_hex(5)}",
            "match_code": f"PBM-{random.randint(100000, 999999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "field_id": field.get("field_id"),
            "field_name": field.get("name"),
            "city": field.get("city"),
            "game_mode": game_mode,
            "match_date": booking.get("booking_date"),
            "start_time": booking.get("start_time"),
            "duration_minutes": random.choice([30, 45, 60, 90, 120]),
            "rounds_count": rounds,
            "team_a_name": team_a,
            "team_b_name": team_b,
            "team_a_score": score_a,
            "team_b_score": score_b,
            "winner_team": winner,
            "draw": score_a == score_b,
            "team_a_players": random.randint(3, 10),
            "team_b_players": random.randint(3, 10),
            "team_a_eliminations": random.randint(5, 80),
            "team_b_eliminations": random.randint(5, 80),
            "team_a_flags": random.randint(0, 5) if "Flag" in game_mode else 0,
            "team_b_flags": random.randint(0, 5) if "Flag" in game_mode else 0,
            "paintballs_used": random.randint(500, 15000),
            "first_elimination_team": random.choice([team_a, team_b]),
            "first_elimination_seconds": random.randint(5, 180),
            "longest_round_minutes": random.randint(5, 25),
            "shortest_round_minutes": random.randint(1, 8),
            "mvp_player_name": self._person(),
            "mvp_team": winner,
            "mvp_eliminations": random.randint(3, 20),
            "referee_name": self._person(),
            "field_weather": random.choice(["Sunny", "Hot", "Cloudy", "Windy", "Dusty", "Cool"]),
            "temperature_c": round(random.uniform(18, 43), 1),
            "safety_incidents": random.randint(0, 1),
            "incident_notes": random.choice([None, None, None, "Minor mask fog complaint", "Player tripped on uneven ground", "Paintball broke in barrel"]),
            "photos_taken": random.randint(0, 25),
            "video_url": f"https://cdn.paintball.example.sa/matches/{secrets.token_hex(4)}.mp4" if random.choice([False, False, True]) else None,
            "currency": "SAR",
            "status": status or random.choice(["completed", "completed", "completed", "completed", "aborted", "cancelled"]),
            "notes": random.choice(["", "Very close match", "Dominant team performance", "Great defense", "Fast rounds", "Birthday group loved it"]),
        }

    @keyword("Generate Paintball Equipment Rental")
    def generate_paintball_equipment_rental(self, field=None, player=None, equipment_item=None, status=None):
        """Generates paintball equipment rental with items, deposit, condition, return, fees and status.

        Arguments:
        - ``field`` (default ``None``): Optional field value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``equipment_item`` (default ``None``): Optional equipment item value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``field_id``, ``field_name``, ``city``, ``player_id``, ``player_name``, ``phone``, ``equipment_item``, ``brand``, ``model``, ``asset_code``, ``size``, ``color``, ``serial_number``, ``rented_at``, ``returned_at``, ``returned``, ``condition_out``, ``condition_in``, ``fee``, ``deposit``, ``deposit_paid``, ``deposit_refunded``, ``damage_fee``, ``damage_notes``, ``late_fee``, ``paintballs_used``, ``co2_refills``, ``currency``, ``payment_method``, ``payment_status``, ``staff_name``, ``sanitized``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Paintball Equipment Rental |
        """
        field = field or self.generate_paintball_field()
        player = player or self.generate_paintball_player(city=field.get("city"))
        equipment_item = equipment_item or random.choice(self.EQUIPMENT_ITEMS)
        if equipment_item not in self.EQUIPMENT_ITEMS:
            equipment_item = "Paintball Marker"
        rented = self._now() - timedelta(hours=random.randint(1, 8))
        returned = random.choice([False, False, False, True])
        fee = round(random.uniform(15, 180), 2)
        deposit = round(random.uniform(0, 300), 2)
        return {
            "rental_id": f"pbrt_{secrets.token_hex(5)}",
            "rental_number": f"PBR-{rented.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "field_id": field.get("field_id"),
            "field_name": field.get("name"),
            "city": field.get("city"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "phone": player.get("phone"),
            "equipment_item": equipment_item,
            "brand": random.choice(self.MARKER_BRANDS) if equipment_item == "Paintball Marker" else random.choice(["Tippmann", "Empire", "Valken", "GI Sportz", "JT", "HK Army"]),
            "model": random.choice(["Tippmann 98", "Tippmann Cronus", "Eclipse EMEK", "Empire Mini GS", "Spyder Victor", "BT-4 Combat"]) if equipment_item == "Paintball Marker" else random.choice(["Standard", "Pro", "Thermal", "Large", "Medium"]),
            "asset_code": f"PB-{random.randint(10000, 99999)}",
            "size": random.choice(["S", "M", "L", "XL", "XXL", "One Size"]) if equipment_item in ("Jersey", "Gloves", "Vest", "Mask/Goggles") else None,
            "color": random.choice(["Black", "Camo", "Red", "Blue", "Green", "Grey"]),
            "serial_number": f"PBS-{secrets.token_hex(4).upper()}",
            "rented_at": self._iso(rented),
            "returned_at": self._iso(rented + timedelta(hours=random.randint(1, 5))) if returned else None,
            "returned": returned,
            "condition_out": random.choice(["excellent", "good", "good", "fair"]),
            "condition_in": random.choice([None, "excellent", "good", "fair", "damaged"]),
            "fee": fee,
            "deposit": deposit,
            "deposit_paid": deposit if random.choice([True, True, False]) else 0.0,
            "deposit_refunded": deposit if returned and random.choice([True, True, False]) else 0.0,
            "damage_fee": round(random.uniform(0, 250), 2) if returned and random.choice([False, False, True]) else 0.0,
            "damage_notes": random.choice([None, None, None, "Cracked mask lens", "Broken hopper feedneck", "Leaking tank O-ring", "Torn jersey"]),
            "late_fee": round(random.uniform(0, 60), 2) if not returned and random.choice([False, True]) else 0.0,
            "paintballs_used": random.randint(100, 2000) if equipment_item == "Paintball Marker" else None,
            "co2_refills": random.randint(0, 4) if equipment_item == "CO2 Tank" else None,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Group Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "staff_name": self._person(),
            "sanitized": random.choice([True, True, False]),
            "status": status or ("returned" if returned else random.choice(["reserved", "picked_up", "out", "out", "overdue", "damaged", "lost", "cancelled"])),
            "notes": random.choice(["", "Player rented full set", "Deposit held", "Mask anti-fog applied", "Extra tank requested", "Returned after first game"]),
        }

    @keyword("Generate Paintball Tournament")
    def generate_paintball_tournament(self, field=None, days_from_now=None, status=None):
        """Generates a paintball tournament with format, schedule, teams, prizes, standings and status.

        Arguments:
        - ``field`` (default ``None``): Optional field value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``name``, ``field_id``, ``field_name``, ``city``, ``tournament_date``, ``start_time``, ``end_time``, ``format``, ``game_modes``, ``teams_max``, ``teams_registered``, ``players_per_team``, ``entry_fee_per_team``, ``currency``, ``prize_pool``, ``first_prize``, ``second_prize``, ``third_prize``, ``trophies``, ``medals``, ``jerseys``, ``paintballs_included_per_team``, ``air_refills_included``, ``referees_count``, ``fields_used``, ``registration_deadline``, ``checkin_minutes``, ``spectators_allowed``, ``live_scoreboard``, ``live_stream``, ``sponsor``, ``organizer_name``, ``organizer_phone``, ``winner_team``, ``runner_up_team``, ``standings``, ``results_published``, ``photos_count``, ``status``, ``notes``, ``rank``, ``team``, ``points``.

        Example:
        | ${result}= | Generate Paintball Tournament |
        """
        field = field or self.generate_paintball_field()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 30]))
        teams = random.randint(6, 32)
        fee = round(random.uniform(250, 900), 2)
        return {
            "tournament_id": f"pbtn_{secrets.token_hex(4)}",
            "tournament_code": f"PBT-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{field.get('name')} {random.choice(['Paintball Open', 'Battle Cup', 'Desert Classic', 'Scenario Championship', 'Speedball Cup', 'Team Showdown'])} {day.year}",
            "field_id": field.get("field_id"),
            "field_name": field.get("name"),
            "city": field.get("city"),
            "tournament_date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "10:00"]),
            "end_time": random.choice(["17:00", "18:00", "19:00", "20:00"]),
            "format": random.choice(["Single Elimination", "Double Elimination", "Round Robin", "Group Stage + Knockout", "Scenario Campaign"]),
            "game_modes": random.sample(field.get("game_modes", self.GAME_MODES), k=min(len(field.get("game_modes", self.GAME_MODES)), random.randint(2, 4))),
            "teams_max": teams * 2,
            "teams_registered": teams,
            "players_per_team": random.choice([3, 4, 5, 6, 8]),
            "entry_fee_per_team": fee,
            "currency": "SAR",
            "prize_pool": round(random.uniform(3000, 50000), 2),
            "first_prize": round(random.uniform(1500, 25000), 2),
            "second_prize": round(random.uniform(750, 12000), 2),
            "third_prize": round(random.uniform(300, 6000), 2),
            "trophies": random.choice([True, True, False]),
            "medals": random.choice([True, True, False]),
            "jerseys": random.choice([False, False, True]),
            "paintballs_included_per_team": random.choice([1000, 2000, 3000, 5000]),
            "air_refills_included": True,
            "referees_count": random.randint(5, 25),
            "fields_used": random.randint(1, int(field.get("fields_count", 3) or 3)),
            "registration_deadline": (day - timedelta(days=random.randint(1, 14))).isoformat(),
            "checkin_minutes": random.choice([15, 30, 45]),
            "spectators_allowed": random.choice([True, True, False]),
            "live_scoreboard": random.choice([True, True, False]),
            "live_stream": random.choice([False, False, True]),
            "sponsor": random.choice([None, "Paintball Gear Co.", "Energy Drink Brand", "Local Sports Store"]),
            "organizer_name": self._person(),
            "organizer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "winner_team": random.choice(self.TEAM_NAMES) if day < date.today() else None,
            "runner_up_team": random.choice(self.TEAM_NAMES) if day < date.today() else None,
            "standings": [{"rank": i + 1, "team": random.choice(self.TEAM_NAMES), "points": random.randint(10, 100)} for i in range(min(4, teams))],
            "results_published": random.choice([False, True]) if day <= date.today() else False,
            "photos_count": random.randint(0, 80) if day <= date.today() else 0,
            "status": status or ("completed" if day < date.today() else random.choice(["announced", "registration_open", "registration_open", "entries_closed", "scheduled", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Scenario championship", "Speedball teams welcome", "High prize pool", "Beginner division available", "Live scoring available"]),
        }

    @keyword("Generate Paintball Membership")
    def generate_paintball_membership(self, field=None, player=None, tier=None, status=None):
        """Generates a paintball membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``field`` (default ``None``): Optional field value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``field_id``, ``field_name``, ``city``, ``player_id``, ``player_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``discount_percent``, ``free_visits_included``, ``free_visits_used``, ``paintballs_discount_percent``, ``marker_rental_discount_percent``, ``free_marker_rental``, ``priority_booking``, ``free_air_refills``, ``free_gun_setup``, ``birthday_guest_passes``, ``team_discount_percent``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Student``, ``Family``, ``Team``.

        Example:
        | ${result}= | Generate Paintball Membership |
        """
        field = field or self.generate_paintball_field()
        player = player or self.generate_paintball_player(city=field.get("city"))
        tier = tier or random.choice(["Basic", "Silver", "Gold", "VIP", "Student", "Family", "Team"])
        price_map = {"Basic": 199, "Silver": 399, "Gold": 699, "VIP": 1199, "Student": 149, "Family": 899, "Team": 999}
        price = round(float(price_map.get(tier, 399)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"pbms_{secrets.token_hex(5)}",
            "membership_number": f"PBM-{random.randint(100000, 999999)}",
            "field_id": field.get("field_id"),
            "field_name": field.get("name"),
            "city": field.get("city"),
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
            "discount_percent": {"Basic": 10, "Silver": 15, "Gold": 20, "VIP": 25, "Student": 15, "Family": 20, "Team": 20}.get(tier, 15),
            "free_visits_included": {"Basic": 1, "Silver": 2, "Gold": 4, "VIP": 8, "Student": 2, "Family": 6, "Team": 8}.get(tier, 2),
            "free_visits_used": random.randint(0, 4),
            "paintballs_discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 25, "Student": 10, "Family": 15, "Team": 20}.get(tier, 10),
            "marker_rental_discount_percent": random.choice([0, 10, 20, 25]),
            "free_marker_rental": tier in ("Gold", "VIP", "Team") or random.choice([False, True]),
            "priority_booking": tier in ("Gold", "VIP", "Family", "Team"),
            "free_air_refills": random.choice([True, True, False]),
            "free_gun_setup": tier in ("VIP", "Team") or random.choice([False, False, True]),
            "birthday_guest_passes": random.randint(0, 5),
            "team_discount_percent": random.choice([0, 5, 10, 15]),
            "loyalty_points": random.randint(0, 5000),
            "total_saved": round(random.uniform(0, 2000), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Regular weekend player", "Team member", "VIP member", "Family membership", "Owns own marker"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }
