import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class VRArcadeDataGenerator:
    """
    Robot Framework library for VR-arcade test data: arcades, stations, games,
    session bookings, played sessions, headset maintenance, memberships and
    tournaments.

    Examples:
    | ${arcade}= | Generate VR Arcade | city=Riyadh |
    | ${station}= | Generate VR Station | arcade=${arcade} |
    | ${booking}= | Generate VR Session Booking | station=${station} | game=${game} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GAME_GENRES = ["Action", "Adventure", "Horror", "Rhythm", "Sports", "Racing", "Puzzle", "Shooter", "Escape Room", "Sandbox", "Multiplayer Arena", "Educational", "Music", "Fitness"]
    HEADSET_TYPES = ["Meta Quest 3", "Meta Quest 2", "HTC Vive Pro 2", "Valve Index", "PlayStation VR2", "Pico 4 Enterprise", "HP Reverb G2", "Varjo Aero"]
    CONTROLLER_TYPES = ["Touch Controllers", "Index Controllers", "Vive Wands", "PS VR2 Sense", "Pico Controllers", "Hand Tracking"]
    STATION_TYPES = ["Standing Station", "Room-Scale Station", "Seated Station", "Multiplayer Arena Lane", "Racing Simulator", "Flight Simulator", "Omni Treadmill", "Kids Station"]
    SESSION_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "in_session", "completed", "completed", "cancelled", "no_show"]
    MAINTENANCE_TYPES = ["Lens Cleaning", "Controller Drift Check", "Battery Replacement", "Firmware Update", "Cable Replacement", "Face Pad Replacement", "Sensor Calibration", "Full Diagnostics", "Sanitization"]
    MEMBERSHIP_TIERS = ["Starter", "Regular", "Pro Gamer", "Family", "Student", "Unlimited", "VIP"]
    TOURNAMENT_FORMATS = ["Single Elimination", "Double Elimination", "Round Robin", "Swiss", "Team Battle", "Time Trial", "Weekly League"]
    GAME_RATINGS = ["E", "E10+", "T", "M", "PEGI 3", "PEGI 7", "PEGI 12", "PEGI 16", "PEGI 18"]
    AGE_GROUPS = ["Kids 7-11", "Teens 12-17", "Adults 18+", "Family"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    ARCADE_NAMES = ["VR Zone", "Reality X", "Immersive Hub", "Portal VR", "MetaWorld Arcade", "Next Level VR", "Virtuoso Arena", "The VR Experience"]
    GAME_NAMES = ["Beat Saber Arena", "Space Station Escape", "Zombie Outbreak", "Mystery Mansion", "Sky Dive", "Racing Legends", "Pirate Voyage", "Ninja Challenge", "Mars Explorer", "Dance Clash", "Horror Hospital", "Puzzle Kingdom", "Superhero Academy", "Ocean Deep", "Security Breach", "Boxing Champion"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(VRArcadeDataGenerator.FIRST_NAMES)} {random.choice(VRArcadeDataGenerator.LAST_NAMES)}"

    @keyword("Get VR Arcade Game Genres")
    def get_vr_arcade_game_genres(self):
        """Returns supported VR game genres.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get VR Arcade Game Genres |
        """
        return list(self.GAME_GENRES)

    @keyword("Get VR Headset Types")
    def get_vr_headset_types(self):
        """Returns supported VR headset models.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get VR Headset Types |
        """
        return list(self.HEADSET_TYPES)

    @keyword("Generate VR Arcade")
    def generate_vr_arcade(self, name=None, city=None, status=None):
        """Generates a VR arcade with stations, headsets, games, facilities, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``arcade_id``, ``arcade_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``opened_year``, ``floor_area_sqm``, ``stations_count``, ``room_scale_stations``, ``seated_stations``, ``multiplayer_arena``, ``racing_simulators``, ``flight_simulator``, ``omni_treadmills``, ``kids_zone``, ``party_rooms``, ``headsets_count``, ``headset_brands``, ``controller_sets``, ``games_library_count``, ``game_genres``, ``operating_software``, ``session_length_minutes``, ``price_per_station_hour``, ``multiplayer_price_per_hour``, ``monthly_membership_price``, ``currency``, ``sanitization_between_sessions``, ``premium_headset_count``, ``spectator_screens``, ``cafe``, ``party_packages``, ``birthday_packages``, ``tournaments``, ``coaches_available``, ``staff_count``, ``opening_hours``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate VR Arcade |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.ARCADE_NAMES)} {city}"
        stations = random.randint(2, 20)
        return {
            "arcade_id": f"vra_{secrets.token_hex(4)}",
            "arcade_code": f"VR-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@vrarcade.example.sa",
            "opened_year": random.randint(2017, 2024),
            "floor_area_sqm": round(random.uniform(80, 1000), 1),
            "stations_count": stations,
            "room_scale_stations": random.randint(1, max(1, stations // 2)),
            "seated_stations": random.randint(1, max(1, stations // 3)),
            "multiplayer_arena": random.choice([True, True, False]),
            "racing_simulators": random.randint(0, 6),
            "flight_simulator": random.choice([False, False, True]),
            "omni_treadmills": random.randint(0, 4),
            "kids_zone": random.choice([True, True, False]),
            "party_rooms": random.randint(0, 3),
            "headsets_count": stations + random.randint(1, 6),
            "headset_brands": random.sample(self.HEADSET_TYPES, k=random.randint(1, 3)),
            "controller_sets": stations * 2 + random.randint(2, 8),
            "games_library_count": random.randint(10, 120),
            "game_genres": random.sample(self.GAME_GENRES, k=random.randint(4, 8)),
            "operating_software": random.choice(["Springboard VR", "Synthesis VR", "VRM", "SteamVR", "Custom Booking System", "Local Arcade Manager"]),
            "session_length_minutes": random.choice([30, 45, 60, 90]),
            "price_per_station_hour": round(random.uniform(60, 220), 2),
            "multiplayer_price_per_hour": round(random.uniform(100, 350), 2),
            "monthly_membership_price": round(random.uniform(200, 800), 2),
            "currency": "SAR",
            "sanitization_between_sessions": True,
            "premium_headset_count": random.randint(0, 4),
            "spectator_screens": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "party_packages": random.choice([True, True, False]),
            "birthday_packages": random.choice([True, True, False]),
            "tournaments": random.choice([True, True, False]),
            "coaches_available": random.choice([True, True, False]),
            "staff_count": random.randint(3, 25),
            "opening_hours": random.choice(["10:00-23:00", "10:00-00:00", "12:00-01:00", "09:00-22:00", "11:00-23:00"]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 2000),
            "status": status or random.choice(["open", "open", "open", "busy", "new", "renovation", "closed"]),
            "notes": random.choice(["", "New VR racing simulators", "Hosts tournaments", "Great for birthdays", "Latest headsets", "Private party rooms"]),
        }

    @keyword("Generate VR Station")
    def generate_vr_station(self, arcade=None, station_type=None, status=None):
        """Generates a VR station with headset, controllers, play area, games, sanitization and status.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``station_type`` (default ``None``): Optional station type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``station_id``, ``station_code``, ``arcade_id``, ``arcade_name``, ``city``, ``station_type``, ``floor_area_sqm``, ``play_area_m``, ``headset_type``, ``headset_serial``, ``headset_battery_percent``, ``headset_battery_health_percent``, ``controller_types``, ``controller_count``, ``tracking_type``, ``base_stations``, ``pc_spec``, ``games_installed``, ``multiplayer_ready``, ``seated_only``, ``accessible``, ``age_min``, ``max_player_weight_kg``, ``hygiene_kit``, ``disposable_mask_cover``, ``screen_mirroring``, ``stationary_floor_markers``, ``last_cleaned_at``, ``last_calibration_date``, ``last_firmware_update``, ``firmware_version``, ``fault_reported``, ``fault_description``, ``current_session_id``, ``sessions_today``, ``hours_used_total``, ``hourly_rate``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate VR Station |
        """
        arcade = arcade or self.generate_vr_arcade()
        station_type = station_type or random.choice(self.STATION_TYPES)
        if station_type not in self.STATION_TYPES:
            station_type = "Room-Scale Station"
        headset = random.choice(arcade.get("headset_brands", self.HEADSET_TYPES))
        return {
            "station_id": f"vrst_{secrets.token_hex(4)}",
            "station_code": f"ST-{random.randint(1, 60):02d}",
            "arcade_id": arcade.get("arcade_id"),
            "arcade_name": arcade.get("name"),
            "city": arcade.get("city"),
            "station_type": station_type,
            "floor_area_sqm": round(random.uniform(4, 40), 1),
            "play_area_m": f"{random.choice([2, 3, 4, 5])}x{random.choice([2, 3, 4, 5])}",
            "headset_type": headset,
            "headset_serial": f"HS-{secrets.token_hex(5).upper()}",
            "headset_battery_percent": random.randint(20, 100),
            "headset_battery_health_percent": random.randint(75, 100),
            "controller_types": random.sample(self.CONTROLLER_TYPES, k=random.randint(1, 2)),
            "controller_count": random.choice([2, 2, 2, 4]),
            "tracking_type": random.choice(["Inside-out", "Outside-in base stations", "Hybrid"]),
            "base_stations": random.randint(0, 4),
            "pc_spec": random.choice(["RTX 4070 / i7 / 32GB", "RTX 3080 / i7 / 32GB", "RTX 3060 / i5 / 16GB", "Standalone Headset", "RTX 4090 / i9 / 64GB"]),
            "games_installed": random.sample(self.GAME_NAMES, k=random.randint(4, 10)),
            "multiplayer_ready": random.choice([True, True, False]),
            "seated_only": station_type == "Seated Station",
            "accessible": random.choice([True, True, False]),
            "age_min": random.choice([6, 7, 8, 10, 12, 16]),
            "max_player_weight_kg": random.choice([100, 110, 120, 130]),
            "hygiene_kit": True,
            "disposable_mask_cover": random.choice([True, True, False]),
            "screen_mirroring": random.choice([True, True, False]),
            "stationary_floor_markers": random.choice([True, True, False]),
            "last_cleaned_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 180))),
            "last_calibration_date": (date.today() - timedelta(days=random.randint(0, 20))).isoformat(),
            "last_firmware_update": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "firmware_version": f"v{random.randint(1, 8)}.{random.randint(0, 9)}.{random.randint(0, 9)}",
            "fault_reported": random.choice([False, False, False, True]),
            "fault_description": random.choice([None, None, None, "Controller drift", "Lens scratched", "Battery drains fast", "Tracking jitter", "HDMI cable loose", "Fan noisy"]),
            "current_session_id": None,
            "sessions_today": random.randint(0, 14),
            "hours_used_total": random.randint(10, 4000),
            "hourly_rate": round(float(arcade.get("price_per_station_hour", 120)), 2),
            "currency": "SAR",
            "status": status or random.choice(["available", "available", "available", "in_use", "reserved", "maintenance", "sanitizing", "offline"]),
            "notes": random.choice(["", "Most popular station", "New headset", "Great for kids", "Requires calibration", "Arena station"]),
        }

    @keyword("Generate VR Game")
    def generate_vr_game(self, arcade=None, genre=None, status=None):
        """Generates a VR game with genre, players, duration, age rating, comfort, price and status.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``genre`` (default ``None``): Optional movie genre override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``game_id``, ``game_code``, ``title``, ``genre``, ``developer``, ``platform``, ``arcade_id``, ``arcade_name``, ``description``, ``min_players``, ``max_players``, ``multiplayer``, ``coop``, ``competitive``, ``single_player``, ``duration_minutes``, ``session_price``, ``currency``, ``difficulty``, ``age_rating``, ``min_age``, ``comfort_level``, ``motion_sickness_risk``, ``seated_playable``, ``room_scale_required``, ``activity_level``, ``horror_elements``, ``jumpscares``, ``motion_controls``, ``hand_tracking``, ``leaderboard_enabled``, ``achievements``, ``language_support``, ``local_high_score``, ``total_plays``, ``average_rating``, ``reviews_count``, ``price_to_buy``, ``license_owned``, ``installed_on_stations``, ``updated_version``, ``last_updated``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate VR Game |
        """
        arcade = arcade or self.generate_vr_arcade()
        genre = genre or random.choice(self.GAME_GENRES)
        if genre not in self.GAME_GENRES:
            genre = "Action"
        name = random.choice(self.GAME_NAMES)
        duration = random.choice([10, 15, 20, 30, 45, 60])
        price = round(random.uniform(40, 180), 2)
        return {
            "game_id": f"vrg_{secrets.token_hex(4)}",
            "game_code": f"GM-{random.randint(1000, 9999)}",
            "title": name,
            "genre": genre,
            "developer": random.choice(["Beat Games", "Owlchemy Labs", "Survios", "Ubisoft", "Sony Interactive", "Cloudhead Games", "Vertigo Games", "Local Studio"]),
            "platform": random.choice(["SteamVR", "Meta Quest", "PlayStation VR2", "Cross-platform", "PC VR"]),
            "arcade_id": arcade.get("arcade_id"),
            "arcade_name": arcade.get("name"),
            "description": f"Popular {genre.lower()} VR experience for arcade play.",
            "min_players": random.randint(1, 2),
            "max_players": random.randint(1, 6),
            "multiplayer": random.choice([True, True, False]),
            "coop": random.choice([True, False]),
            "competitive": random.choice([True, False]),
            "single_player": random.choice([True, True, False]),
            "duration_minutes": duration,
            "session_price": price,
            "currency": "SAR",
            "difficulty": random.choice(["easy", "easy", "medium", "hard"]),
            "age_rating": random.choice(self.GAME_RATINGS),
            "min_age": random.choice([7, 8, 10, 12, 16, 18]),
            "comfort_level": random.choice(["comfortable", "comfortable", "moderate", "intense"]),
            "motion_sickness_risk": random.choice(["low", "low", "medium", "high"]),
            "seated_playable": random.choice([True, False]),
            "room_scale_required": random.choice([True, True, False]),
            "activity_level": random.choice(["low", "moderate", "moderate", "high"]),
            "horror_elements": genre == "Horror" or random.choice([False, False]),
            "jumpscares": genre == "Horror" and random.choice([True, False]),
            "motion_controls": True,
            "hand_tracking": random.choice([False, False, True]),
            "leaderboard_enabled": random.choice([True, True, False]),
            "achievements": random.choice([True, False]),
            "language_support": random.sample(["English", "Arabic", "French", "German", "Spanish"], k=random.randint(1, 3)),
            "local_high_score": random.randint(1000, 50000),
            "total_plays": random.randint(20, 12000),
            "average_rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 900),
            "price_to_buy": round(random.uniform(40, 180), 2),
            "license_owned": random.choice([True, True, False]),
            "installed_on_stations": random.randint(1, int(arcade.get("stations_count", 5))),
            "updated_version": f"v1.{random.randint(0, 9)}.{random.randint(0, 5)}",
            "last_updated": (date.today() - timedelta(days=random.randint(1, 360))).isoformat(),
            "status": status or random.choice(["active", "active", "active", "active", "seasonal", "maintenance", "hidden", "retired"]),
            "notes": random.choice(["", "Most played game", "Great for beginners", "Multiplayer favorite", "Not for sensitive players", "Recent update"]),
        }

    @keyword("Generate VR Session Booking")
    def generate_vr_session_booking(self, station=None, game=None, players_count=None, days_from_now=None, status=None):
        """Generates a VR session booking with schedule, players, station, game, price, add-ons and status.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``game`` (default ``None``): Optional game value; the default or a generated value is used when omitted.
        - ``players_count`` (default ``None``): Optional number of players items; randomized when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``arcade_name``, ``city``, ``station_id``, ``station_code``, ``station_type``, ``headset_type``, ``game_id``, ``game_title``, ``game_genre``, ``booking_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``players_count``, ``lead_player_name``, ``lead_player_phone``, ``lead_player_email``, ``player_names``, ``booking_type``, ``booking_channel``, ``age_group``, ``min_age_in_group``, ``experience_level``, ``base_price``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``waiver_signed``, ``parental_consent_required``, ``parental_consent_signed``, ``headset_hygiene_acknowledged``, ``motion_sickness_waiver``, ``coach_included``, ``birthday_package``, ``cake_ordered``, ``checked_in``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate VR Session Booking |
        """
        station = station or self.generate_vr_station()
        game = game or self.generate_vr_game(arcade=station.get("arcade") if isinstance(station.get("arcade"), dict) else None)
        players = int(players_count) if players_count is not None else random.randint(1, 4)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22])
        duration = int(game.get("duration_minutes", 30))
        station_hourly = float(station.get("hourly_rate", 120))
        base = round(station_hourly * (duration / 60.0) * max(1, (players + 1) // 2), 2)
        extras = []
        extra_total = 0.0
        for extra, cost in random.sample([("Extra 30 minutes", 80), ("Party room 1 hour", 200), ("Soft drinks", 25), ("Tournament entry", 50), ("Photo package", 40), ("VR beginner coaching", 75)], k=random.randint(0, 2)):
            extras.append({"extra": extra, "price": float(cost)})
            extra_total += cost
        subtotal = round(base + extra_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2)
        lead = self._person()
        start_dt = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30]), tzinfo=timezone.utc)
        return {
            "booking_id": f"vrbk_{secrets.token_hex(5)}",
            "booking_reference": f"VRB-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "arcade_name": station.get("arcade_name"),
            "city": station.get("city"),
            "station_id": station.get("station_id"),
            "station_code": station.get("station_code"),
            "station_type": station.get("station_type"),
            "headset_type": station.get("headset_type"),
            "game_id": game.get("game_id"),
            "game_title": game.get("title"),
            "game_genre": game.get("genre"),
            "booking_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start_dt.minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "players_count": players,
            "lead_player_name": lead,
            "lead_player_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "lead_player_email": f"player_{secrets.token_hex(3)}@example.sa",
            "player_names": [lead] + [self._person() for _ in range(players - 1)],
            "booking_type": random.choice(["Open Play", "Private Session", "Birthday Party", "Corporate Event", "Tournament", "School Group", "Date Night", "Family Session"]),
            "booking_channel": random.choice(["Walk-in", "Website", "Phone", "WhatsApp", "Aggregator", "Member App"]),
            "age_group": random.choice(self.AGE_GROUPS),
            "min_age_in_group": random.randint(7, 35),
            "experience_level": random.choice(["First time", "Beginner", "Intermediate", "Experienced", "Competitive"]),
            "base_price": base,
            "extras": extras,
            "extras_total": round(extra_total, 2),
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "VR10", "BIRTHDAY15", "STUDENT20"]),
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer", "Gift Card"]),
            "payment_status": "paid" if deposit >= total else ("deposit_paid" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "waiver_signed": random.choice([True, True, True, False]),
            "parental_consent_required": False,
            "parental_consent_signed": random.choice([True, True, False]),
            "headset_hygiene_acknowledged": random.choice([True, True, False]),
            "motion_sickness_waiver": random.choice([True, True, False]),
            "coach_included": random.choice([False, False, True]),
            "birthday_package": random.choice([False, False, True]),
            "cake_ordered": random.choice([False, False, True]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "status": status or random.choice(self.SESSION_STATUSES),
            "notes": random.choice(["", "First-time players", "Birthday booking", "Corporate team event", "Requested coach", "Mild motion sickness in group"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))),
        }

    @keyword("Generate VR Session Record")
    def generate_vr_session_record(self, booking=None, station=None, game=None, status=None):
        """Generates a completed/played VR session with scores, duration, comfort, hygiene and status.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``game`` (default ``None``): Optional game value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_number``, ``booking_id``, ``booking_reference``, ``arcade_name``, ``station_id``, ``station_code``, ``headset_type``, ``headset_serial``, ``game_id``, ``game_title``, ``game_genre``, ``players_count``, ``lead_player_name``, ``started_at``, ``ended_at``, ``planned_duration_minutes``, ``actual_duration_minutes``, ``extended_minutes``, ``completed``, ``score_team``, ``score_top_player``, ``high_score_beaten``, ``levels_completed``, ``difficulty_selected``, ``coach_assisted``, ``tutorial_skipped``, ``player_rating``, ``would_play_again``, ``motion_sickness_reported``, ``motion_sickness_severity``, ``break_taken``, ``sweat_level``, ``headset_hygiene_done``, ``face_pad_changed``, ``controller_battery_remaining_percent``, ``headset_battery_remaining_percent``, ``technical_issue``, ``photos_taken``, ``feedback``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate VR Session Record |
        """
        booking = booking or self.generate_vr_session_booking()
        station = station or self.generate_vr_station()
        game = game or self.generate_vr_game()
        started = self._now() - timedelta(hours=random.randint(1, 72))
        duration = int(booking.get("duration_minutes", 30))
        ended = started + timedelta(minutes=duration + random.randint(-3, 8))
        return {
            "session_id": f"vrs_{secrets.token_hex(5)}",
            "session_number": f"SES-{started.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "arcade_name": booking.get("arcade_name"),
            "station_id": station.get("station_id") or booking.get("station_id"),
            "station_code": station.get("station_code") or booking.get("station_code"),
            "headset_type": station.get("headset_type") or booking.get("headset_type"),
            "headset_serial": station.get("headset_serial"),
            "game_id": game.get("game_id") or booking.get("game_id"),
            "game_title": game.get("title") or booking.get("game_title"),
            "game_genre": game.get("genre") or booking.get("game_genre"),
            "players_count": booking.get("players_count"),
            "lead_player_name": booking.get("lead_player_name"),
            "started_at": self._iso(started),
            "ended_at": self._iso(ended),
            "planned_duration_minutes": duration,
            "actual_duration_minutes": int((ended - started).total_seconds() // 60),
            "extended_minutes": random.choice([0, 0, 0, 15, 30]),
            "completed": random.choice([True, True, True, False]),
            "score_team": random.randint(500, 25000),
            "score_top_player": random.randint(500, 12000),
            "high_score_beaten": random.choice([False, False, False, True]),
            "levels_completed": random.randint(0, 12),
            "difficulty_selected": random.choice(["easy", "normal", "hard", "expert"]),
            "coach_assisted": random.choice([False, False, True]),
            "tutorial_skipped": random.choice([False, True]),
            "player_rating": random.randint(3, 5),
            "would_play_again": random.choice([True, True, True, False]),
            "motion_sickness_reported": random.choice([False, False, False, True]),
            "motion_sickness_severity": random.choice(["none", "none", "mild", "moderate", "severe"]) if random.choice([False, True]) else "none",
            "break_taken": random.choice([False, False, True]),
            "sweat_level": random.choice(["none", "light", "light", "moderate", "heavy"]),
            "headset_hygiene_done": random.choice([True, True, True, False]),
            "face_pad_changed": random.choice([False, False, False, True]),
            "controller_battery_remaining_percent": random.randint(10, 100),
            "headset_battery_remaining_percent": random.randint(5, 100),
            "technical_issue": random.choice([None, None, None, "Controller drift", "Tracking loss", "Audio glitch", "Headset overheated", "Game crash"]),
            "photos_taken": random.randint(0, 8),
            "feedback": random.choice(["", "Awesome experience", "Loved Beat Saber", "A bit intense", "Great coach", "Will come back"]),
            "notes": random.choice(["", "Birthday group", "High score achieved", "Player needed break", "Clean up done"]),
            "status": status or random.choice(["completed", "completed", "completed", "completed", "aborted", "technical_issue"]),
        }

    @keyword("Generate VR Headset Maintenance")
    def generate_vr_headset_maintenance(self, station=None, maintenance_type=None, status=None):
        """Generates a VR headset maintenance record with tasks, parts, technician, downtime and status.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``maintenance_type`` (default ``None``): Optional maintenance type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``work_order_number``, ``arcade_name``, ``station_id``, ``station_code``, ``headset_type``, ``headset_serial``, ``maintenance_type``, ``scheduled_date``, ``start_time``, ``duration_hours``, ``technician``, ``tasks``, ``tasks_count``, ``parts_replaced``, ``parts_cost``, ``labor_cost``, ``total_cost``, ``station_downtime_hours``, ``firmware_updated``, ``firmware_version_after``, ``sanitized``, ``diagnostics_passed``, ``issue_found``, ``issue_resolved``, ``parts_ordered``, ``eta_parts_days``, ``follow_up_required``, ``technician_notes``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate VR Headset Maintenance |
        """
        station = station or self.generate_vr_station()
        maintenance_type = maintenance_type or random.choice(self.MAINTENANCE_TYPES)
        if maintenance_type not in self.MAINTENANCE_TYPES:
            maintenance_type = "Lens Cleaning"
        day = date.today() + timedelta(days=random.choice([-10, -2, 0, 0, 1, 2, 3, 5, 7]))
        hours = round(random.uniform(0.2, 4), 1)
        tasks = random.sample(["Clean lenses with microfiber", "Disinfect face pad", "Check controllers", "Test buttons", "Update firmware", "Calibrate tracking", "Check cables", "Test audio", "Battery health check", "Replace face pad", "Clean sensors", "Run game test"], k=random.randint(3, 6))
        return {
            "maintenance_id": f"vrm_{secrets.token_hex(5)}",
            "work_order_number": f"VRM-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "arcade_name": station.get("arcade_name"),
            "station_id": station.get("station_id"),
            "station_code": station.get("station_code"),
            "headset_type": station.get("headset_type"),
            "headset_serial": station.get("headset_serial"),
            "maintenance_type": maintenance_type,
            "scheduled_date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "11:00", "22:00", "23:00"]),
            "duration_hours": hours,
            "technician": self._person(),
            "tasks": tasks,
            "tasks_count": len(tasks),
            "parts_replaced": random.sample(["Face pad", "Controller battery", "USB cable", "Lens protector", "Head strap", "Controller grip", "Charging dock"], k=random.randint(0, 2)),
            "parts_cost": round(random.uniform(0, 800), 2),
            "labor_cost": round(hours * random.uniform(100, 350), 2),
            "total_cost": 0.0,
            "station_downtime_hours": round(hours * random.uniform(1.0, 1.6), 1),
            "firmware_updated": random.choice([True, False]),
            "firmware_version_after": f"v{random.randint(1, 9)}.{random.randint(0, 9)}.{random.randint(0, 9)}",
            "sanitized": random.choice([True, True, True, False]),
            "diagnostics_passed": random.choice([True, True, True, False]),
            "issue_found": random.choice([None, None, None, "Controller drift", "Scratched lens", "Weak battery", "Loose hinge", "Overheating", "Face pad worn", "Cable damaged"]),
            "issue_resolved": random.choice([True, True, False]),
            "parts_ordered": random.choice([False, False, True]),
            "eta_parts_days": random.randint(1, 10) if random.choice([False, True]) else None,
            "follow_up_required": random.choice([False, False, True]),
            "technician_notes": random.choice(["", "Headset clean and ready", "Replaced face pad", "Controller drift still present", "Battery health low", "Firmware updated"]),
            "currency": "SAR",
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "completed", "needs_parts", "failed", "cancelled"]),
            "notes": random.choice(["", "Before opening", "Sent to vendor", "Routine weekly check", "Station back online"]),
        }

    @keyword("Generate VR Membership")
    def generate_vr_membership(self, arcade=None, member_name=None, tier=None, status=None):
        """Generates a VR arcade membership with tier, benefits, validity, usage, payments and status.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``arcade_id``, ``arcade_name``, ``city``, ``member_name``, ``member_phone``, ``member_email``, ``age``, ``tier``, ``price``, ``currency``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``included_hours_month``, ``hours_used_this_period``, ``discount_percent``, ``free_guest_passes``, ``guest_passes_remaining``, ``priority_booking``, ``free_tournament_entry``, ``free_locker``, ``birthday_perk``, ``sessions_attended``, ``favorite_game``, ``favorite_genre``, ``loyalty_points``, ``payment_method``, ``payment_status``, ``waiver_signed``, ``status``, ``notes``, ``created_at``, ``Starter``, ``Regular``, ``Pro Gamer``, ``Family``, ``Student``, ``Unlimited``, ``VIP``.

        Example:
        | ${result}= | Generate VR Membership |
        """
        arcade = arcade or self.generate_vr_arcade()
        member_name = member_name or self._person()
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Regular"
        price_map = {"Starter": 199, "Regular": 349, "Pro Gamer": 599, "Family": 799, "Student": 249, "Unlimited": 999, "VIP": 1499}
        price = round(float(price_map.get(tier, 349)) * random.uniform(0.95, 1.1), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"vrmem_{secrets.token_hex(5)}",
            "membership_number": f"VRMB-{random.randint(100000, 999999)}",
            "arcade_id": arcade.get("arcade_id"),
            "arcade_name": arcade.get("name"),
            "city": arcade.get("city"),
            "member_name": member_name,
            "member_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "member_email": f"member_{secrets.token_hex(3)}@example.sa",
            "age": random.randint(10, 65),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "included_hours_month": {"Starter": 2, "Regular": 4, "Pro Gamer": 8, "Family": 8, "Student": 4, "Unlimited": 999, "VIP": 999}.get(tier, 4),
            "hours_used_this_period": random.randint(0, 8),
            "discount_percent": {"Starter": 5, "Regular": 10, "Pro Gamer": 15, "Family": 15, "Student": 20, "Unlimited": 20, "VIP": 25}.get(tier, 10),
            "free_guest_passes": {"Starter": 0, "Regular": 1, "Pro Gamer": 2, "Family": 4, "Student": 0, "Unlimited": 2, "VIP": 4}.get(tier, 1),
            "guest_passes_remaining": random.randint(0, 4),
            "priority_booking": tier in ("Pro Gamer", "Unlimited", "VIP", "Family"),
            "free_tournament_entry": tier in ("Pro Gamer", "VIP"),
            "free_locker": random.choice([False, True]),
            "birthday_perk": random.choice([True, True, False]),
            "sessions_attended": random.randint(0, 80),
            "favorite_game": random.choice(self.GAME_NAMES),
            "favorite_genre": random.choice(self.GAME_GENRES),
            "loyalty_points": random.randint(0, 3000),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "waiver_signed": random.choice([True, True, False]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "frozen", "cancelled", "pending"])),
            "notes": random.choice(["", "Plays Beat Saber weekly", "Family membership", "Student discount applied", "Auto-renew enabled", "VIP member"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate VR Tournament")
    def generate_vr_tournament(self, arcade=None, game=None, days_from_now=None, status=None):
        """Generates a VR tournament with format, game, schedule, entries, prizes, rules and status.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``game`` (default ``None``): Optional game value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``name``, ``arcade_id``, ``arcade_name``, ``city``, ``game_id``, ``game_title``, ``game_genre``, ``format``, ``tournament_date``, ``start_time``, ``duration_hours``, ``stations_used``, ``max_entries``, ``entries_count``, ``waitlist_count``, ``entry_fee``, ``currency``, ``prize_pool``, ``first_prize``, ``second_prize``, ``third_prize``, ``trophies``, ``medals``, ``merch_prizes``, ``min_age``, ``skill_level``, ``spectators_allowed``, ``live_stream``, ``coach_allowed``, ``rules``, ``organizer_name``, ``sponsor``, ``prize_awarded``, ``results_published``, ``photos_count``, ``rating``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate VR Tournament |
        """
        arcade = arcade or self.generate_vr_arcade()
        game = game or self.generate_vr_game(arcade=arcade)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 30]))
        entries = random.randint(4, 64)
        fee = round(random.uniform(30, 200), 2)
        return {
            "tournament_id": f"vrtn_{secrets.token_hex(4)}",
            "tournament_code": f"VRT-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{arcade.get('name')} {random.choice(['VR Challenge', 'Gaming Cup', 'Weekend Showdown', 'League Final', 'Championship', 'Beat Saber Clash', 'Racing Grand Prix'])}",
            "arcade_id": arcade.get("arcade_id"),
            "arcade_name": arcade.get("name"),
            "city": arcade.get("city"),
            "game_id": game.get("game_id"),
            "game_title": game.get("title"),
            "game_genre": game.get("genre"),
            "format": random.choice(self.TOURNAMENT_FORMATS),
            "tournament_date": day.isoformat(),
            "start_time": random.choice(["12:00", "14:00", "16:00", "18:00", "20:00"]),
            "duration_hours": random.choice([2, 3, 4, 5, 6, 8]),
            "stations_used": random.randint(2, 12),
            "max_entries": random.choice([16, 24, 32, 48, 64]),
            "entries_count": entries,
            "waitlist_count": random.randint(0, 15),
            "entry_fee": fee,
            "currency": "SAR",
            "prize_pool": round(random.uniform(0, 15000), 2),
            "first_prize": round(random.uniform(0, 5000), 2),
            "second_prize": round(random.uniform(0, 2500), 2),
            "third_prize": round(random.uniform(0, 1000), 2),
            "trophies": random.choice([True, True, False]),
            "medals": random.choice([True, False]),
            "merch_prizes": random.choice([True, False]),
            "min_age": random.choice([10, 12, 14, 16, 18]),
            "skill_level": random.choice(["Beginner", "Intermediate", "Advanced", "All levels"]),
            "spectators_allowed": random.choice([True, True, False]),
            "live_stream": random.choice([False, False, True]),
            "coach_allowed": random.choice([False, True]),
            "rules": random.sample(["Single match per round", "Best of three rounds", "No outside controllers", "Check-in 30 min before", "Time limit 5 min per round", "Referee decision final"], k=random.randint(2, 4)),
            "organizer_name": self._person(),
            "sponsor": random.choice(["Meta Quest", "Local Gaming Store", "Energy Drink Brand", "Telecom Partner", "None"]),
            "prize_awarded": random.choice([False, False, True]) if day < date.today() else False,
            "results_published": random.choice([False, False, True]) if day <= date.today() else False,
            "photos_count": random.randint(0, 25) if day <= date.today() else 0,
            "rating": round(random.uniform(4.0, 5.0), 1) if day < date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["announced", "registration_open", "registration_open", "entries_closed", "scheduled", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Bring your own controllers", "Sponsored event", "Family-friendly", "Live streamed", "Repeat participants welcome"]),
        }
