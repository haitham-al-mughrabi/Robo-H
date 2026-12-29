import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class LaserTagDataGenerator:
    """
    Robot Framework library for laser-tag test data: arenas, teams, players,
    bookings, games, equipment, memberships and tournaments.

    Examples:
    | ${arena}= | Generate Laser Tag Arena | city=Riyadh |
    | ${team}= | Generate Laser Tag Team | arena=${arena} |
    | ${booking}= | Generate Laser Tag Booking | arena=${arena} | team=${team} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GAME_MODES = ["Team Deathmatch", "Capture the Flag", "Domination", "King of the Hill", "Elimination", "VIP Protection", "Zombie Survival", "Free-for-All", "Search and Destroy", "Last Team Standing", "Glow Tag", "Base Defense"]
    ARENA_ZONES = ["Main Arena", "Laser Maze", "Bunker Zone", "Two-Story Tower", "Forest Zone", "Space Station Zone", "Urban Village", "Trenches", "Vault Room", "Sniping Gallery", "Stealth Corridor", "Command Center"]
    TEAM_NAMES = ["Red Squad", "Blue Vipers", "Ghost Team", "Shadow Wolves", "Alpha Blasters", "Neon Ninjas", "Thunder Squad", "Crimson Ravens", "Cyber Hawks", "Storm Breakers"]
    EQUIPMENT_TYPES = ["Laser Tagger Rifle", "Laser Pistol", "Vest Sensor", "Headband Sensor", "Base Unit", "Control Tablet", "Charging Dock", "Team Flag", "Respawning Station", "Scoreboard Hub"]
    PLAYER_LEVELS = ["Rookie", "Beginner", "Intermediate", "Advanced", "Elite", "Marksman", "Sniper", "Strategist"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "briefing", "playing", "completed", "completed", "cancelled", "no_show"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    ARENA_NAMES = ["Laser Quest Riyadh", "Laser Arena Zone", "Laserstorm", "Battle Zone Laser Tag", "Laser Maze", "Tag Arena", "Laser Combat", "Galaxy Laser Tag"]
    WEAPON_BRANDS = ["Laserforce", "Zone Laser Tag", "Delta Strike", "Laserblast", "Laser Maxx", "Photon", "Laser Runner"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(LaserTagDataGenerator.FIRST_NAMES)} {random.choice(LaserTagDataGenerator.LAST_NAMES)}"

    @keyword("Get Laser Tag Game Modes")
    def get_laser_tag_game_modes(self):
        """Returns supported laser tag game modes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Laser Tag Game Modes |
        """
        return list(self.GAME_MODES)

    @keyword("Get Laser Tag Arena Zones")
    def get_laser_tag_arena_zones(self):
        """Returns supported laser tag arena zone names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Laser Tag Arena Zones |
        """
        return list(self.ARENA_ZONES)

    @keyword("Generate Laser Tag Arena")
    def generate_laser_tag_arena(self, name=None, city=None, status=None):
        """Generates a laser tag arena with zones, gear, pricing, facilities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``arena_id``, ``arena_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``opened_year``, ``area_sqm``, ``arena_zones``, ``game_modes``, ``player_capacity``, ``teams_capacity``, ``laser_taggers_count``, ``vests_count``, ``charging_stations``, ``weapon_brand``, ``equipment_version``, ``smoke_machines``, ``fog_zone``, ``glow_lighting``, ``camera_system``, ``scoreboards_count``, ``briefing_room``, ``party_room``, ``party_room_capacity``, ``cafe``, ``lockers``, ``vending_machines``, ``air_conditioned``, ``spectator_area``, ``game_duration_minutes``, ``minimum_players``, ``price_per_player``, ``private_hire_price``, ``party_package_price``, ``birthday_package_includes_food``, ``group_discount_min_players``, ``group_discount_percent``, ``membership_available``, ``currency``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``staff_count``, ``game_masters_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Laser Tag Arena |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.ARENA_NAMES)} {city}"
        return {
            "arena_id": f"ltar_{secrets.token_hex(4)}",
            "arena_code": f"LT-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@lasertag.example.sa",
            "website": f"https://www.lasertag_{secrets.token_hex(2)}.example.sa",
            "opened_year": random.randint(2010, 2024),
            "area_sqm": round(random.uniform(250, 2500), 1),
            "arena_zones": random.sample(self.ARENA_ZONES, k=random.randint(5, 10)),
            "game_modes": random.sample(self.GAME_MODES, k=random.randint(5, 10)),
            "player_capacity": random.randint(10, 80),
            "teams_capacity": random.randint(2, 8),
            "laser_taggers_count": random.randint(10, 80),
            "vests_count": random.randint(10, 80),
            "charging_stations": random.randint(2, 12),
            "weapon_brand": random.choice(self.WEAPON_BRANDS),
            "equipment_version": f"v{random.randint(2, 9)}.{random.randint(0, 9)}",
            "smoke_machines": random.choice([True, True, False]),
            "fog_zone": random.choice([True, True, False]),
            "glow_lighting": random.choice([True, True, False]),
            "camera_system": random.choice([True, True, False]),
            "scoreboards_count": random.randint(1, 6),
            "briefing_room": random.choice([True, True, False]),
            "party_room": random.choice([True, True, False]),
            "party_room_capacity": random.randint(0, 50),
            "cafe": random.choice([True, False]),
            "lockers": random.choice([True, True, False]),
            "vending_machines": random.choice([True, False]),
            "air_conditioned": True,
            "spectator_area": random.choice([True, True, False]),
            "game_duration_minutes": random.choice([20, 30, 45, 60]),
            "minimum_players": random.choice([4, 6, 8, 10]),
            "price_per_player": round(random.uniform(35, 95), 2),
            "private_hire_price": round(random.uniform(600, 2800), 2),
            "party_package_price": round(random.uniform(400, 2200), 2),
            "birthday_package_includes_food": random.choice([True, True, False]),
            "group_discount_min_players": random.choice([6, 8, 10, 12]),
            "group_discount_percent": random.choice([10, 15, 20]),
            "membership_available": random.choice([True, True, False]),
            "currency": "SAR",
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "staff_count": random.randint(4, 35),
            "game_masters_count": random.randint(1, 8),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 3000),
            "opening_hours": random.choice(["10:00-23:00", "12:00-00:00", "10:00-01:00", "11:00-23:00", "14:00-02:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Great for birthdays", "Large group favorite", "New game modes", "Corporate events popular", "Glow tag nights", "Friendly game masters"]),
        }

    @keyword("Generate Laser Tag Team")
    def generate_laser_tag_team(self, arena=None, team_name=None, status=None):
        """Generates a laser tag team with colors, members, stats, captain and status.

        Arguments:
        - ``arena`` (default ``None``): Optional arena value; the default or a generated value is used when omitted.
        - ``team_name`` (default ``None``): Optional team name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``team_id``, ``team_code``, ``team_name``, ``arena_id``, ``arena_name``, ``city``, ``team_color``, ``secondary_color``, ``motto``, ``captain_name``, ``captain_phone``, ``members_count``, ``members``, ``average_age``, ``team_type``, ``home_arena``, ``preferred_game_mode``, ``favorite_zone``, ``games_played``, ``games_won``, ``win_rate_percent``, ``total_eliminations``, ``total_score``, ``best_streak``, ``league_division``, ``ranking``, ``championships_won``, ``coach_name``, ``team_song``, ``practice_night``, ``practice_time``, ``membership_status``, ``joined_date``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Laser Tag Team |
        """
        arena = arena or self.generate_laser_tag_arena()
        team_name = team_name or random.choice(self.TEAM_NAMES)
        members = random.randint(2, 8)
        wins = random.randint(0, 80)
        games = wins + random.randint(0, 60)
        return {
            "team_id": f"lttm_{secrets.token_hex(4)}",
            "team_code": f"TM-{random.randint(1000, 9999)}",
            "team_name": team_name,
            "arena_id": arena.get("arena_id"),
            "arena_name": arena.get("name"),
            "city": arena.get("city"),
            "team_color": random.choice(["Red", "Blue", "Green", "Yellow", "Purple", "Orange", "Cyan", "Pink"]),
            "secondary_color": random.choice(["Black", "White", "Gold", "Silver", "Neon Green"]),
            "motto": random.choice(["Strike first, strike fast", "No one gets left behind", "Victory through teamwork", "We own the arena", "Laser sharp, always ready", "Unstoppable force"]),
            "captain_name": self._person(),
            "captain_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "members_count": members,
            "members": [self._person() for _ in range(members)],
            "average_age": random.randint(12, 38),
            "team_type": random.choice(["Friends", "Family", "Corporate", "School", "Birthday Group", "League Team", "Casual"]),
            "home_arena": arena.get("name"),
            "preferred_game_mode": random.choice(arena.get("game_modes", self.GAME_MODES)),
            "favorite_zone": random.choice(arena.get("arena_zones", self.ARENA_ZONES)),
            "games_played": games,
            "games_won": wins,
            "win_rate_percent": round(wins * 100.0 / max(1, games), 1),
            "total_eliminations": random.randint(50, 5000),
            "total_score": random.randint(1000, 80000),
            "best_streak": random.randint(1, 15),
            "league_division": random.choice(["Beginner", "Intermediate", "Advanced", "Open", "Corporate League", "Youth League"]),
            "ranking": random.randint(1, 200),
            "championships_won": random.randint(0, 8),
            "coach_name": random.choice([None, None, self._person()]),
            "team_song": random.choice(["Eye of the Tiger", "Thunder", "We Will Rock You", "Believer", "Hall of Fame"]),
            "practice_night": random.choice(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]),
            "practice_time": random.choice(["17:00", "18:00", "19:00", "20:00", "21:00"]),
            "membership_status": random.choice(["Active", "Active", "Active", "Inactive"]),
            "joined_date": (date.today() - timedelta(days=random.randint(30, 1200))).isoformat(),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(0, 200),
            "status": status or random.choice(["active", "active", "active", "active", "recruiting", "inactive"]),
            "notes": random.choice(["", "Strong communication", "Loves capture the flag", "Birthday team", "Corporate regulars", "Fast improvement", "Very competitive"]),
        }

    @keyword("Generate Laser Tag Player")
    def generate_laser_tag_player(self, name=None, skill_level=None, city=None, status=None):
        """Generates a laser tag player with level, stats, preferences, gear, contacts and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``skill_level`` (default ``None``): Optional skill level value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``skill_level``, ``play_style``, ``favorite_game_mode``, ``favorite_zone``, ``accuracy_percent``, ``shots_fired``, ``shots_hit``, ``eliminations``, ``deaths``, ``assists``, ``best_score``, ``k_d_ratio``, ``games_played``, ``wins_count``, ``mvp_awards``, ``favorite_weapon``, ``prefers_vest_style``, ``has_own_headband``, ``has_membership``, ``membership_tier``, ``team_id``, ``preferred_day``, ``preferred_contact``, ``emergency_contact``, ``emergency_phone``, ``referral_source``, ``loyalty_points``, ``birthday``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Laser Tag Player |
        """
        name = name or self._person()
        skill_level = skill_level or random.choice(self.PLAYER_LEVELS)
        if skill_level not in self.PLAYER_LEVELS:
            skill_level = "Intermediate"
        city = city or random.choice(self.CITIES)
        age = random.randint(6, 60)
        return {
            "player_id": f"ltpl_{secrets.token_hex(4)}",
            "player_number": f"LP-{random.randint(100000, 999999)}",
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
            "play_style": random.choice(["Aggressive", "Defensive", "Flanker", "Sniper", "Support", "Strategist", "Runner"]),
            "favorite_game_mode": random.choice(self.GAME_MODES),
            "favorite_zone": random.choice(self.ARENA_ZONES),
            "accuracy_percent": round(random.uniform(25, 85), 1),
            "shots_fired": random.randint(50, 20000),
            "shots_hit": random.randint(20, 12000),
            "eliminations": random.randint(10, 4000),
            "deaths": random.randint(10, 3000),
            "assists": random.randint(0, 1500),
            "best_score": random.randint(500, 30000),
            "k_d_ratio": round(random.uniform(0.5, 3.5), 2),
            "games_played": random.randint(1, 400),
            "wins_count": random.randint(0, 250),
            "mvp_awards": random.randint(0, 40),
            "favorite_weapon": random.choice(["Rifle", "Pistol", "Long-barrel Rifle", "Compact Blaster", "Dual Pistols"]),
            "prefers_vest_style": random.choice(["Standard Vest", "Light Vest", "Chest Harness"]),
            "has_own_headband": random.choice([False, False, True]),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(["Basic", "Silver", "Gold", "VIP", "Team"]) if random.choice([False, True]) else None,
            "team_id": f"lttm_{secrets.token_hex(3)}" if random.choice([False, True]) else None,
            "preferred_day": random.choice(["Weekend", "Weekday", "Evening", "Afternoon"]),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Birthday party", "School", "Corporate event"]),
            "loyalty_points": random.randint(0, 5000),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "Very accurate", "Loves sniper role", "Team captain", "Birthday regular", "Fast learner", "Plays with family"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Laser Tag Booking")
    def generate_laser_tag_booking(self, arena=None, team=None, player=None, game_mode=None, days_from_now=None, status=None):
        """Generates a laser tag booking with participants, mode, schedule, pricing, payment and status.

        Arguments:
        - ``arena`` (default ``None``): Optional arena value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``game_mode`` (default ``None``): Optional game mode value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``arena_id``, ``arena_name``, ``city``, ``team_id``, ``team_name``, ``organizer_name``, ``organizer_phone``, ``game_mode``, ``booking_date``, ``start_time``, ``start_at``, ``end_at``, ``games_count``, ``duration_per_game_minutes``, ``total_duration_minutes``, ``briefing_minutes``, ``players_count``, ``adults_count``, ``children_count``, ``teams_count``, ``players_per_team``, ``private_arena``, ``birthday_party``, ``birthday_person_name``, ``corporate_event``, ``company_name``, ``party_room_reserved``, ``food_package``, ``food_package_price``, ``scoreboard_requested``, ``game_master_requested``, ``glow_session``, ``price_per_player``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``waiver_signed``, ``safety_briefing_completed``, ``checked_in``, ``checked_in_at``, ``games_completed``, ``average_team_score``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Laser Tag Booking |
        """
        arena = arena or self.generate_laser_tag_arena()
        team = team or self.generate_laser_tag_team(arena)
        player = player or self.generate_laser_tag_player(city=arena.get("city"))
        game_mode = game_mode or random.choice(arena.get("game_modes", self.GAME_MODES))
        if game_mode not in self.GAME_MODES:
            game_mode = "Team Deathmatch"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(10, 22)
        players_count = random.randint(int(arena.get("minimum_players", 4) or 4), 24)
        duration = int(arena.get("game_duration_minutes", 30) or 30)
        games_count = random.choice([1, 2, 3])
        unit = float(arena.get("price_per_player", 60))
        subtotal = round(unit * players_count * games_count, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        return {
            "booking_id": f"ltbk_{secrets.token_hex(5)}",
            "booking_reference": f"LT-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "arena_id": arena.get("arena_id"),
            "arena_name": arena.get("name"),
            "city": arena.get("city"),
            "team_id": team.get("team_id"),
            "team_name": team.get("team_name"),
            "organizer_name": player.get("name"),
            "organizer_phone": player.get("phone"),
            "game_mode": game_mode,
            "booking_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration * games_count + 20)),
            "games_count": games_count,
            "duration_per_game_minutes": duration,
            "total_duration_minutes": duration * games_count + 20,
            "briefing_minutes": 20,
            "players_count": players_count,
            "adults_count": random.randint(1, max(1, players_count // 2)),
            "children_count": random.randint(0, players_count // 3),
            "teams_count": random.choice([2, 2, 2, 3, 4]),
            "players_per_team": max(1, players_count // 2),
            "private_arena": random.choice([False, False, True]),
            "birthday_party": random.choice([False, False, True]),
            "birthday_person_name": self._person() if random.choice([False, True]) else None,
            "corporate_event": random.choice([False, False, True]),
            "company_name": random.choice([None, None, "Gulf Tech", "Saudi Retail Group", "City Logistics"]) if random.choice([False, True]) else None,
            "party_room_reserved": random.choice([False, True]),
            "food_package": random.choice([False, False, True]),
            "food_package_price": round(random.uniform(0, 800), 2) if random.choice([False, True]) else 0.0,
            "scoreboard_requested": random.choice([False, True]),
            "game_master_requested": random.choice([False, True]),
            "glow_session": random.choice([False, False, True]),
            "price_per_player": unit,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "TAG10", "GROUP15", "BIRTHDAY20"]),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Phone", "Website", "Walk-in", "App", "WhatsApp", "Instagram"]),
            "waiver_signed": random.choice([True, True, True, False]),
            "safety_briefing_completed": random.choice([True, True, False]) if day <= date.today() else False,
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 40))) if day <= date.today() and random.choice([False, True]) else None,
            "games_completed": games_count if day < date.today() else 0,
            "average_team_score": random.randint(500, 8000) if day < date.today() else None,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "notes": random.choice(["", "Birthday group", "First time playing", "Corporate team event", "Glow session requested", "Private game preferred", "Need 2 teams"]),
            "status": status or random.choice(self.BOOKING_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Laser Tag Game")
    def generate_laser_tag_game(self, booking=None, arena=None, game_mode=None, status=None):
        """Generates a played laser tag game with teams, scores, awards, duration, weather and status.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``arena`` (default ``None``): Optional arena value; the default or a generated value is used when omitted.
        - ``game_mode`` (default ``None``): Optional game mode value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``game_id``, ``game_code``, ``booking_id``, ``booking_reference``, ``arena_id``, ``arena_name``, ``city``, ``game_mode``, ``game_number_in_booking``, ``game_date``, ``started_at``, ``duration_minutes``, ``players_count``, ``teams_count``, ``teams``, ``winner_team``, ``winning_score``, ``losing_score``, ``score_margin``, ``total_laser_shots``, ``total_hits``, ``total_eliminations``, ``accuracy_percent``, ``dominant_zone``, ``most_used_zone``, ``mvp_player_name``, ``mvp_score``, ``best_accuracy_player``, ``highest_streak``, ``base_captures``, ``flags_captured``, ``tie``, ``overtime``, ``sudden_death``, ``game_master_name``, ``difficulty``, ``equipment_issues``, ``weather_affected``, ``photos_taken``, ``live_scoreboard_url``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Laser Tag Game |
        """
        booking = booking or self.generate_laser_tag_booking()
        arena = arena or {"arena_id": booking.get("arena_id"), "name": booking.get("arena_name"), "city": booking.get("city")}
        game_mode = game_mode or booking.get("game_mode", random.choice(self.GAME_MODES))
        teams = random.randint(2, 4)
        scores = [{"team": random.choice(self.TEAM_NAMES), "score": random.randint(500, 9000), "eliminations": random.randint(10, 150), "accuracy_percent": round(random.uniform(25, 85), 1)} for _ in range(teams)]
        scores.sort(key=lambda t: t["score"], reverse=True)
        return {
            "game_id": f"ltgm_{secrets.token_hex(5)}",
            "game_code": f"LTG-{random.randint(100000, 999999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "arena_id": arena.get("arena_id"),
            "arena_name": arena.get("name"),
            "city": arena.get("city"),
            "game_mode": game_mode,
            "game_number_in_booking": random.randint(1, int(booking.get("games_count", 1) or 1)),
            "game_date": booking.get("booking_date"),
            "started_at": self._iso(self._now() - timedelta(hours=random.randint(1, 48))),
            "duration_minutes": int(booking.get("duration_per_game_minutes", 30) or 30),
            "players_count": int(booking.get("players_count", 8) or 8),
            "teams_count": teams,
            "teams": scores,
            "winner_team": scores[0]["team"],
            "winning_score": scores[0]["score"],
            "losing_score": scores[1]["score"] if len(scores) > 1 else 0,
            "score_margin": scores[0]["score"] - (scores[1]["score"] if len(scores) > 1 else 0),
            "total_laser_shots": random.randint(400, 12000),
            "total_hits": random.randint(100, 6000),
            "total_eliminations": random.randint(50, 3000),
            "accuracy_percent": round(random.uniform(25, 85), 1),
            "dominant_zone": random.choice(self.ARENA_ZONES),
            "most_used_zone": random.choice(self.ARENA_ZONES),
            "mvp_player_name": self._person(),
            "mvp_score": random.randint(1500, 12000),
            "best_accuracy_player": self._person(),
            "highest_streak": random.randint(3, 18),
            "base_captures": random.randint(0, 8),
            "flags_captured": random.randint(0, 5) if "Capture" in game_mode else 0,
            "tie": scores[0]["score"] == (scores[1]["score"] if len(scores) > 1 else -1),
            "overtime": random.choice([False, False, False, True]),
            "sudden_death": random.choice([False, False, True]),
            "game_master_name": self._person(),
            "difficulty": random.choice(["Easy", "Normal", "Hard", "Extreme"]),
            "equipment_issues": random.choice([None, None, None, "One tagger low battery", "Vest sensor not registering", "Scoreboard delay"]),
            "weather_affected": False,
            "photos_taken": random.randint(0, 10),
            "live_scoreboard_url": f"https://scores.lasertag.example.sa/game/{secrets.token_hex(4)}",
            "currency": "SAR",
            "status": status or random.choice(["completed", "completed", "completed", "completed", "aborted", "paused"]),
            "notes": random.choice(["", "Great match", "Close finish", "Dominant performance", "Team stuck in maze", "MVP scored last elimination", "Birthday group loved it"]),
        }

    @keyword("Generate Laser Tag Equipment")
    def generate_laser_tag_equipment(self, arena=None, equipment_type=None, status=None):
        """Generates laser tag equipment inventory with identifiers, condition, battery, maintenance and status.

        Arguments:
        - ``arena`` (default ``None``): Optional arena value; the default or a generated value is used when omitted.
        - ``equipment_type`` (default ``None``): Optional equipment type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``equipment_id``, ``asset_code``, ``equipment_type``, ``arena_id``, ``arena_name``, ``city``, ``brand``, ``model``, ``serial_number``, ``firmware_version``, ``color``, ``team_color``, ``range_meters``, ``weight_grams``, ``battery_type``, ``battery_percent``, ``charging_cycles``, ``condition``, ``in_use``, ``assigned_team``, ``last_used_date``, ``usage_hours``, ``last_maintenance_date``, ``next_maintenance_date``, ``issue_reported``, ``available``, ``price_per_use``, ``replacement_cost``, ``warranty_expiry``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Laser Tag Equipment |
        """
        arena = arena or self.generate_laser_tag_arena()
        equipment_type = equipment_type or random.choice(self.EQUIPMENT_TYPES)
        if equipment_type not in self.EQUIPMENT_TYPES:
            equipment_type = "Laser Tagger Rifle"
        battery = random.choice([0, 15, 35, 55, 75, 95, 100]) if equipment_type in ("Laser Tagger Rifle", "Laser Pistol", "Vest Sensor", "Headband Sensor") else None
        return {
            "equipment_id": f"lteq_{secrets.token_hex(4)}",
            "asset_code": f"EQ-{random.randint(10000, 99999)}",
            "equipment_type": equipment_type,
            "arena_id": arena.get("arena_id"),
            "arena_name": arena.get("name"),
            "city": arena.get("city"),
            "brand": random.choice(["Laserforce", "Zone Laser Tag", "Delta Strike", "Laserblast", "Laser Maxx", "Photon"]),
            "model": random.choice(["M4 Laser", "Predator", "Blaster X", "Viper", "Helios", "Nova", "Recon", "Striker"]),
            "serial_number": f"LTS-{secrets.token_hex(5).upper()}",
            "firmware_version": f"v{random.randint(1, 5)}.{random.randint(0, 9)}.{random.randint(0, 9)}",
            "color": random.choice(["Red", "Blue", "Green", "Yellow", "Orange", "Purple"]),
            "team_color": random.choice(["Red", "Blue", "Green", "Yellow"]),
            "range_meters": random.choice([100, 120, 150, 200, 250, 300]),
            "weight_grams": random.randint(500, 1800),
            "battery_type": random.choice(["Li-ion pack", "AA", "Rechargeable lithium", "N/A"]),
            "battery_percent": battery,
            "charging_cycles": random.randint(0, 800),
            "condition": random.choice(["excellent", "good", "good", "fair", "needs_repair"]),
            "in_use": random.choice([False, False, False, True]),
            "assigned_team": random.choice([None, None, "Red Squad", "Blue Vipers", "Ghost Team"]),
            "last_used_date": (date.today() - timedelta(days=random.randint(0, 60))).isoformat(),
            "usage_hours": random.randint(0, 2500),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "next_maintenance_date": (date.today() + timedelta(days=random.randint(1, 90))).isoformat(),
            "issue_reported": random.choice([None, None, None, "Battery drains fast", "Trigger response slow", "IR receiver weak", "Missing strap", "Firmware outdated", "Vest sensor loose"]),
            "available": random.choice([True, True, True, False]),
            "price_per_use": round(random.uniform(25, 95), 2),
            "replacement_cost": round(random.uniform(800, 4500), 2),
            "warranty_expiry": (date.today() + timedelta(days=random.randint(0, 500))).isoformat(),
            "currency": "SAR",
            "status": status or random.choice(["available", "available", "available", "in_use", "charging", "maintenance", "retired", "missing"]),
            "notes": random.choice(["", "New firmware", "Fast trigger", "Assigned to team red", "Needs battery replacement soon", "Popular model", "Reserved for tournament"]),
        }

    @keyword("Generate Laser Tag Membership")
    def generate_laser_tag_membership(self, arena=None, player=None, tier=None, status=None):
        """Generates a laser tag membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``arena`` (default ``None``): Optional arena value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``arena_id``, ``arena_name``, ``city``, ``player_id``, ``player_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``discount_percent``, ``free_games_included``, ``free_games_used``, ``priority_booking``, ``free_vest_upgrade``, ``free_glow_session``, ``birthday_game_free``, ``party_discount_percent``, ``guest_passes``, ``free_drink``, ``member_since``, ``payment_method``, ``payment_status``, ``loyalty_points``, ``total_saved``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Student``, ``Family``, ``Team``.

        Example:
        | ${result}= | Generate Laser Tag Membership |
        """
        arena = arena or self.generate_laser_tag_arena()
        player = player or self.generate_laser_tag_player(city=arena.get("city"))
        tier = tier or random.choice(["Basic", "Silver", "Gold", "VIP", "Student", "Family", "Team"])
        price_map = {"Basic": 149, "Silver": 299, "Gold": 499, "VIP": 899, "Student": 99, "Family": 699, "Team": 999}
        price = round(float(price_map.get(tier, 299)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"ltms_{secrets.token_hex(5)}",
            "membership_number": f"LTM-{random.randint(100000, 999999)}",
            "arena_id": arena.get("arena_id"),
            "arena_name": arena.get("name"),
            "city": arena.get("city"),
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
            "discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 20, "Student": 10, "Family": 20, "Team": 15}.get(tier, 10),
            "free_games_included": {"Basic": 1, "Silver": 2, "Gold": 4, "VIP": 8, "Student": 2, "Family": 6, "Team": 8}.get(tier, 2),
            "free_games_used": random.randint(0, 4),
            "priority_booking": tier in ("Gold", "VIP", "Family", "Team"),
            "free_vest_upgrade": tier in ("Gold", "VIP", "Team") or random.choice([False, True]),
            "free_glow_session": random.choice([False, False, True]),
            "birthday_game_free": random.choice([True, True, False]),
            "party_discount_percent": random.choice([0, 10, 15, 20]),
            "guest_passes": random.randint(0, 4),
            "free_drink": random.choice([True, False]),
            "member_since": start.isoformat(),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 1400), 2),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Loves team deathmatch", "Birthday regular", "VIP player", "Family membership", "Team league member"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Laser Tag Tournament")
    def generate_laser_tag_tournament(self, arena=None, days_from_now=None, status=None):
        """Generates a laser tag tournament with format, schedule, teams, prizes, results and status.

        Arguments:
        - ``arena`` (default ``None``): Optional arena value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``name``, ``arena_id``, ``arena_name``, ``city``, ``tournament_date``, ``start_time``, ``duration_hours``, ``format``, ``game_modes``, ``teams_max``, ``teams_registered``, ``players_per_team``, ``entry_fee_per_team``, ``currency``, ``prize_pool``, ``first_prize``, ``second_prize``, ``third_prize``, ``trophies``, ``medals``, ``jerseys``, ``glow_mode_final``, ``spectators_allowed``, ``live_scoreboard``, ``live_stream``, ``registration_deadline``, ``checkin_minutes``, ``game_master_count``, ``referees_count``, ``age_min``, ``skill_division``, ``sponsor``, ``organizer_name``, ``organizer_phone``, ``winner_team``, ``runner_up_team``, ``results_published``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Laser Tag Tournament |
        """
        arena = arena or self.generate_laser_tag_arena()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 30]))
        teams = random.randint(4, 24)
        fee = round(random.uniform(50, 250), 2)
        return {
            "tournament_id": f"lttn_{secrets.token_hex(4)}",
            "tournament_code": f"LTT-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{arena.get('name')} {random.choice(['Laser Cup', 'Tag Championship', 'Glow Tournament', 'Battle Royale', 'Masters Cup', 'Team Showdown'])} {day.year}",
            "arena_id": arena.get("arena_id"),
            "arena_name": arena.get("name"),
            "city": arena.get("city"),
            "tournament_date": day.isoformat(),
            "start_time": random.choice(["10:00", "12:00", "14:00", "16:00", "18:00"]),
            "duration_hours": random.choice([4, 6, 8, 10]),
            "format": random.choice(["Single Elimination", "Double Elimination", "Round Robin", "Group + Knockout", "Team Ladder", "King of the Hill"]),
            "game_modes": random.sample(arena.get("game_modes", self.GAME_MODES), k=min(len(arena.get("game_modes", self.GAME_MODES)), random.randint(2, 4))),
            "teams_max": teams * 2,
            "teams_registered": teams,
            "players_per_team": random.choice([3, 4, 5, 6]),
            "entry_fee_per_team": fee,
            "currency": "SAR",
            "prize_pool": round(random.uniform(1000, 25000), 2),
            "first_prize": round(random.uniform(500, 10000), 2),
            "second_prize": round(random.uniform(250, 5000), 2),
            "third_prize": round(random.uniform(100, 2500), 2),
            "trophies": random.choice([True, True, False]),
            "medals": random.choice([True, True, False]),
            "jerseys": random.choice([False, False, True]),
            "glow_mode_final": random.choice([False, True]),
            "spectators_allowed": random.choice([True, True, False]),
            "live_scoreboard": random.choice([True, True, False]),
            "live_stream": random.choice([False, False, True]),
            "registration_deadline": (day - timedelta(days=random.randint(1, 10))).isoformat(),
            "checkin_minutes": random.choice([15, 20, 30]),
            "game_master_count": random.randint(1, 6),
            "referees_count": random.randint(2, 8),
            "age_min": random.choice([8, 10, 12, 14, 16]),
            "skill_division": random.choice(["Beginner", "Intermediate", "Advanced", "Open", "Corporate", "Youth"]),
            "sponsor": random.choice([None, "Local Gaming Store", "Energy Drink Brand", "Telecom Partner"]),
            "organizer_name": self._person(),
            "organizer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "winner_team": random.choice(self.TEAM_NAMES) if day < date.today() else None,
            "runner_up_team": random.choice(self.TEAM_NAMES) if day < date.today() else None,
            "results_published": random.choice([False, True]) if day <= date.today() else False,
            "photos_count": random.randint(0, 60) if day <= date.today() else 0,
            "status": status or ("completed" if day < date.today() else random.choice(["announced", "registration_open", "registration_open", "entries_closed", "scheduled", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Glow final", "Corporate teams welcome", "High prize pool", "Youth division available", "Live scoreboard available"]),
        }
