import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class EscapeRoomDataGenerator:
    """
    Robot Framework library for escape-room test data: venues, rooms, game
    masters, bookings, sessions, hints, reviews and maintenance.

    Examples:
    | ${venue}= | Generate Escape Room Venue | city=Riyadh |
    | ${room}= | Generate Escape Room | venue=${venue} | theme=Egyptian Tomb |
    | ${booking}= | Generate Escape Room Booking | room=${room} | players_count=4 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    THEMES = ["Egyptian Tomb", "Prison Break", "Space Station", "Haunted Mansion", "Bank Heist", "Detective Office", "Pirate Ship", "Wizard Tower", "Zombie Lab", "Secret Bunker", "Lost Temple", "Submarine", "Circus", "Time Machine", "Alien Invasion", "Detective Mystery"]
    DIFFICULTIES = ["Easy", "Easy", "Medium", "Medium", "Hard", "Expert"]
    ROOM_STATUSES = ["active", "active", "active", "active", "maintenance", "renovation", "retired"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "playing", "won", "escaped", "lost", "completed", "cancelled", "no_show"]
    GAME_MASTER_STATUSES = ["active", "active", "active", "training", "on_leave", "inactive"]
    HINT_TYPES = ["Text Hint", "Audio Hint", "Video Hint", "Game Master Visit", "Physical Clue", "UV Light Clue", "Lock Combination Hint", "Key Location Hint"]
    MAINTENANCE_TYPES = ["Prop Replacement", "Lock Service", "Electronics Repair", "Painting & Touch-up", "Lighting Repair", "Puzzle Reset", "Deep Clean", "Safety Inspection"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    VENUE_NAMES = ["Mystery Vault", "Enigma Rooms", "Locked In Riyadh", "Puzzle House", "The Escape Club", "Clue Quest", "Hidden Door", "Escape District"]
    ROOM_NAMES = ["The Lost Tomb", "Cell Block 9", "Orbital Zero", "The Haunted Hall", "Vault Heist", "The Last Case", "Blackbeard's Cabin", "The Wizard's Key", "Patient Zero", "The Secret Bunker", "Temple of Secrets", "Below the Waves"]
    TEAM_NAMES = ["The Detectives", "Puzzle Ninjas", "Escape Artists", "Team Awesome", "The Unlockers", "Mystery Solvers", "Code Breakers", "Birthday Crew", "Office Champions", "Family Squad", "The Clue Hunters", "Last Minute Heroes"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(EscapeRoomDataGenerator.FIRST_NAMES)} {random.choice(EscapeRoomDataGenerator.LAST_NAMES)}"

    @keyword("Get Escape Room Themes")
    def get_escape_room_themes(self):
        """Returns supported escape-room themes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Escape Room Themes |
        """
        return list(self.THEMES)

    @keyword("Get Escape Room Difficulty Levels")
    def get_escape_room_difficulty_levels(self):
        """Returns supported escape-room difficulty levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Escape Room Difficulty Levels |
        """
        return list(self.DIFFICULTIES)

    @keyword("Generate Escape Room Venue")
    def generate_escape_room_venue(self, name=None, city=None, rooms_count=None, status=None):
        """Generates an escape-room venue with rooms, capacity, prices, amenities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``rooms_count`` (default ``None``): Optional number of rooms items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``venue_id``, ``venue_code``, ``name``, ``owner_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``opened_year``, ``rooms_count``, ``max_players_per_room``, ``total_capacity_per_slot``, ``slot_duration_minutes``, ``buffer_minutes``, ``opening_hours``, ``working_days``, ``price_per_player``, ``private_room_fee``, ``student_discount_percent``, ``currency``, ``amenities``, ``languages``, ``kids_friendly``, ``difficulty_levels``, ``avg_escape_rate_percent``, ``rating``, ``reviews_count``, ``booking_channels``, ``locker_availability``, ``accessible``, ``decor_theme``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Escape Room Venue |
        """
        city = city or random.choice(self.CITIES)
        rooms_count = int(rooms_count) if rooms_count is not None else random.randint(2, 12)
        return {
            "venue_id": f"esv_{secrets.token_hex(4)}",
            "venue_code": f"EV-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name or f"{random.choice(self.VENUE_NAMES)} {city}",
            "owner_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {random.choice(['Al Olaya', 'Al Malqa', 'Al Hamra'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"venue_{secrets.token_hex(3)}@escaperoom.example.sa",
            "opened_year": random.randint(2015, 2025),
            "rooms_count": rooms_count,
            "max_players_per_room": random.randint(4, 12),
            "total_capacity_per_slot": rooms_count * random.randint(4, 10),
            "slot_duration_minutes": random.choice([60, 75, 90, 120]),
            "buffer_minutes": random.choice([15, 20, 30]),
            "opening_hours": random.choice(["10:00-23:00", "11:00-00:00", "14:00-23:00", "09:00-22:00"]),
            "working_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(5, 7)),
            "price_per_player": round(random.uniform(60, 180), 2),
            "private_room_fee": round(random.uniform(0, 150), 2),
            "student_discount_percent": random.choice([0, 10, 15, 20]),
            "currency": "SAR",
            "amenities": random.sample(["Waiting Lounge", "Cafe", "Snack Bar", "Photo Booth", "Costume Props", "Lockers", "Parking", "Party Room", "VR Corner", "Board Games"], k=random.randint(3, 7)),
            "languages": random.sample(["Arabic", "English", "Bilingual"], k=random.randint(1, 3)),
            "kids_friendly": random.choice([True, True, False]),
            "difficulty_levels": random.sample(self.DIFFICULTIES, k=random.randint(2, 5)),
            "avg_escape_rate_percent": round(random.uniform(25, 75), 1),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 3500),
            "booking_channels": random.sample(["Website", "Phone", "WhatsApp", "Walk-in", "Aggregator", "Corporate Contract"], k=random.randint(2, 4)),
            "locker_availability": random.choice([True, True, False]),
            "accessible": random.choice([True, False]),
            "decor_theme": random.choice(["Modern", "Industrial", "Cinematic", "Vintage", "Minimalist", "Themed"]),
            "status": status or random.choice(["active", "active", "active", "expanding", "renovation", "closed"]),
            "notes": random.choice(["", "New room opening soon", "Corporate bookings growing", "Weekend slots fully booked", "Renovating lounge"]),
        }

    @keyword("Generate Escape Room")
    def generate_escape_room(self, venue=None, theme=None, difficulty=None, status=None):
        """Generates an escape room with theme, difficulty, capacity, duration, price and status.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``theme`` (default ``None``): Optional theme value; the default or a generated value is used when omitted.
        - ``difficulty`` (default ``None``): Optional difficulty value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``room_id``, ``room_code``, ``name``, ``venue_id``, ``venue_name``, ``city``, ``theme``, ``difficulty``, ``room_number``, ``duration_minutes``, ``min_players``, ``max_players``, ``recommended_players``, ``age_recommendation``, ``fear_level``, ``physical_activity_level``, ``puzzle_count``, ``locks_count``, ``rooms_count``, ``price_per_player``, ``private_room``, ``min_booking``, ``avg_completion_percent``, ``escape_rate_percent``, ``avg_time_used_minutes``, ``fastest_escape_minutes``, ``slowest_win_minutes``, ``hints_available``, ``has_audio_hints``, ``has_video_hints``, ``live_camera``, ``electronic_locks``, ``smoke_effects``, ``strobes``, ``wheelchair_accessible``, ``group_photo_included``, ``photo_price``, ``maintenance_interval_days``, ``last_maintenance_date``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Escape Room |
        """
        venue = venue or self.generate_escape_room_venue()
        theme = theme or random.choice(self.THEMES)
        if theme not in self.THEMES:
            theme = "Detective Mystery"
        difficulty = difficulty or random.choice(self.DIFFICULTIES)
        if difficulty not in self.DIFFICULTIES:
            difficulty = "Medium"
        duration = random.choice([45, 60, 60, 75, 90, 120])
        price = round(random.uniform(60, 190), 2)
        return {
            "room_id": f"esr_{secrets.token_hex(4)}",
            "room_code": f"RM-{random.randint(100, 999)}",
            "name": random.choice(self.ROOM_NAMES),
            "venue_id": venue.get("venue_id"),
            "venue_name": venue.get("name"),
            "city": venue.get("city"),
            "theme": theme,
            "difficulty": difficulty,
            "room_number": random.choice(["Room 1", "Room 2", "Room 3", "Room 4", "Basement A", "Suite 5", "The Vault"]),
            "duration_minutes": duration,
            "min_players": random.randint(2, 3),
            "max_players": random.randint(6, 12),
            "recommended_players": random.randint(3, 8),
            "age_recommendation": random.choice(["All ages", "10+", "12+", "14+", "16+"]),
            "fear_level": random.choice(["none", "low", "moderate", "high"]) if random.random() < 0.4 else "none",
            "physical_activity_level": random.choice(["low", "low", "moderate", "high"]),
            "puzzle_count": random.randint(5, 18),
            "locks_count": random.randint(3, 12),
            "rooms_count": random.randint(1, 5),
            "price_per_player": price,
            "private_room": random.choice([True, True, False]),
            "min_booking": random.randint(2, 4),
            "avg_completion_percent": random.randint(35, 85),
            "escape_rate_percent": round(random.uniform(25, 75), 1),
            "avg_time_used_minutes": random.randint(35, duration),
            "fastest_escape_minutes": random.randint(20, max(21, duration - 10)),
            "slowest_win_minutes": duration,
            "hints_available": random.randint(2, 5),
            "has_audio_hints": random.choice([True, False]),
            "has_video_hints": random.choice([False, False, True]),
            "live_camera": random.choice([True, True, False]),
            "electronic_locks": random.choice([True, True, False]),
            "smoke_effects": random.choice([False, False, True]),
            "strobes": random.choice([False, False, True]),
            "wheelchair_accessible": random.choice([False, False, True]),
            "group_photo_included": random.choice([True, True, False]),
            "photo_price": round(random.uniform(0, 50), 2),
            "maintenance_interval_days": random.choice([7, 14, 30]),
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(0, 20))).isoformat(),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 1200),
            "status": status or random.choice(self.ROOM_STATUSES),
            "notes": random.choice(["", "Highest rated room", "New puzzle installed", "Scary for kids", "Great for corporate teams", "Needs prop repair"]),
        }

    @keyword("Generate Game Master")
    def generate_game_master(self, venue=None, name=None, experience_years=None, status=None):
        """Generates a game master profile with experience, skills, languages, shifts and rating.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``game_master_id``, ``employee_number``, ``name``, ``venue_id``, ``venue_name``, ``city``, ``phone``, ``email``, ``experience_years``, ``rooms_certified``, ``specialties``, ``languages``, ``first_aid_certified``, ``customer_service_training``, ``games_hosted``, ``win_rate_percent``, ``average_rating``, ``reviews_count``, ``shift_pattern``, ``availability``, ``hourly_rate``, ``currency``, ``joined_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Game Master |
        """
        venue = venue or self.generate_escape_room_venue()
        name = name or self._person()
        years = int(experience_years) if experience_years is not None else random.randint(0, 8)
        return {
            "game_master_id": f"esgm_{secrets.token_hex(4)}",
            "employee_number": f"GM-{random.randint(1000, 9999)}",
            "name": name,
            "venue_id": venue.get("venue_id"),
            "venue_name": venue.get("name"),
            "city": venue.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"gm_{secrets.token_hex(3)}@escaperoom.example.sa",
            "experience_years": years,
            "rooms_certified": random.sample(self.THEMES, k=random.randint(2, 6)),
            "specialties": random.sample(["First-time groups", "Corporate events", "Kids parties", "Horror rooms", "VIP clients", "Tournament hosting", "Tech troubleshooting"], k=random.randint(1, 3)),
            "languages": random.sample(["Arabic", "English", "French"], k=random.randint(1, 2)),
            "first_aid_certified": random.choice([True, True, False]),
            "customer_service_training": random.choice([True, True, False]),
            "games_hosted": random.randint(10, 2500),
            "win_rate_percent": round(random.uniform(20, 80), 1),
            "average_rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(0, 700),
            "shift_pattern": random.choice(["Morning", "Evening", "Weekends", "Rotating", "Part-time"]),
            "availability": random.choice(["available", "available", "on_shift", "busy", "on_leave"]),
            "hourly_rate": round(random.uniform(35, 120), 2),
            "currency": "SAR",
            "joined_date": (date.today() - timedelta(days=random.randint(30, 1200))).isoformat(),
            "status": status or random.choice(self.GAME_MASTER_STATUSES),
            "notes": random.choice(["", "Excellent with nervous teams", "Trains new staff", "Available weekends", "Specializes in horror rooms"]),
        }

    @keyword("Generate Escape Room Booking")
    def generate_escape_room_booking(self, room=None, team_name=None, players_count=None, days_from_now=None, status=None):
        """Generates an escape-room booking with slot, team, players, price, add-ons, payment and status.

        Arguments:
        - ``room`` (default ``None``): Optional room/space name override.
        - ``team_name`` (default ``None``): Optional team name override; a realistic value is chosen when omitted.
        - ``players_count`` (default ``None``): Optional number of players items; randomized when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``room_id``, ``room_name``, ``theme``, ``difficulty``, ``venue_id``, ``venue_name``, ``city``, ``team_name``, ``lead_player_name``, ``lead_player_phone``, ``lead_player_email``, ``players_count``, ``min_players``, ``max_players``, ``player_names``, ``booking_type``, ``booking_channel``, ``booking_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``arrival_buffer_minutes``, ``price_per_player``, ``ticket_total``, ``private_room_fee``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``promo_code``, ``age_restriction_acknowledged``, ``waiver_signed``, ``first_time_players``, ``special_requests``, ``checked_in``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Escape Room Booking |
        """
        room = room or self.generate_escape_room()
        team_name = team_name or random.choice(self.TEAM_NAMES)
        min_players = int(room.get("min_players", 2))
        max_players = int(room.get("max_players", 8))
        players = int(players_count) if players_count is not None else random.randint(min_players, max_players)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22])
        price = float(room.get("price_per_player", 100))
        ticket_total = round(price * players, 2)
        private_fee = float(room.get("private_room_fee", 0) or 0) if random.choice([True, False]) else 0.0
        extras = []
        extras_total = 0.0
        for extra, cost in random.sample([("Photo print", 40), ("Birthday cake", 120), ("Party room 30 min", 150), ("Extra hint package", 30), ("Souvenir keychain", 25), ("Costume rental", 50)], k=random.randint(0, 2)):
            extras.append({"extra": extra, "price": float(cost)})
            extras_total += cost
        subtotal = round(ticket_total + private_fee + extras_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2)
        lead = self._person()
        start_dt = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30]), tzinfo=timezone.utc)
        return {
            "booking_id": f"esb_{secrets.token_hex(5)}",
            "booking_reference": f"EB-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "room_id": room.get("room_id"),
            "room_name": room.get("name"),
            "theme": room.get("theme"),
            "difficulty": room.get("difficulty"),
            "venue_id": room.get("venue_id"),
            "venue_name": room.get("venue_name"),
            "city": room.get("city"),
            "team_name": team_name,
            "lead_player_name": lead,
            "lead_player_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "lead_player_email": f"team_{secrets.token_hex(3)}@example.sa",
            "players_count": players,
            "min_players": min_players,
            "max_players": max_players,
            "player_names": [lead] + [self._person() for _ in range(players - 1)],
            "booking_type": random.choice(["Standard", "Birthday Party", "Corporate Event", "School Group", "Date Night", "Family", "Tournament"]),
            "booking_channel": random.choice(["Website", "Phone", "WhatsApp", "Walk-in", "Aggregator", "Corporate Contract"]),
            "booking_date": start_dt.date().isoformat(),
            "start_time": f"{hour:02d}:{start_dt.minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=int(room.get("duration_minutes", 60)))),
            "duration_minutes": int(room.get("duration_minutes", 60)),
            "arrival_buffer_minutes": random.choice([10, 15, 20, 30]),
            "price_per_player": price,
            "ticket_total": ticket_total,
            "private_room_fee": private_fee,
            "extras": extras,
            "extras_total": round(extras_total, 2),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "payment_status": "paid" if deposit >= total else ("deposit_paid" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "promo_code": random.choice([None, None, None, "ESCAPE10", "BIRTHDAY15", "STUDENT20"]),
            "age_restriction_acknowledged": random.choice([True, True, True, False]),
            "waiver_signed": random.choice([True, True, True, False]),
            "first_time_players": random.choice([True, True, False]),
            "special_requests": random.sample(["Wheelchair access", "No jump scares", "Birthday mention", "Quiet room", "Group photo", "Allergy - nuts"], k=random.randint(0, 2)),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "status": status or random.choice(self.BOOKING_STATUSES),
            "notes": random.choice(["", "Corporate group", "Birthday celebration", "First escape room for team", "Requested early arrival", "Repeat customers"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 20))),
        }

    @keyword("Generate Escape Room Session")
    def generate_escape_room_session(self, booking=None, game_master=None, status=None):
        """Generates a played escape-room session with outcome, time, hints, clues and status.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``game_master`` (default ``None``): Optional game master value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_number``, ``booking_id``, ``booking_reference``, ``room_id``, ``room_name``, ``venue_id``, ``venue_name``, ``team_name``, ``game_master_id``, ``game_master_name``, ``players_count``, ``started_at``, ``ended_at``, ``duration_minutes``, ``time_used_minutes``, ``time_remaining_minutes``, ``escaped``, ``outcome``, ``completion_percent``, ``puzzles_solved``, ``clues_found``, ``hints_used``, ``hints_remaining``, ``first_hint_minute``, ``lock_errors_count``, ``damage_reported``, ``cleaning_minutes``, ``reset_required``, ``reset_completed_by``, ``incident_occurred``, ``incident_description``, ``team_photo_taken``, ``photo_sold``, ``player_rating``, ``team_mood``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Escape Room Session |
        """
        booking = booking or self.generate_escape_room_booking()
        game_master = game_master or self.generate_game_master()
        played = self._now() - timedelta(hours=random.randint(1, 72))
        duration = int(booking.get("duration_minutes", 60))
        escaped = random.choice([True, True, False])
        time_used = random.randint(max(10, duration - 30), duration) if escaped else duration
        hints_used = random.randint(0, int(booking.get("players_count", 4)))
        return {
            "session_id": f"ess_{secrets.token_hex(5)}",
            "session_number": f"SES-{played.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "room_id": booking.get("room_id"),
            "room_name": booking.get("room_name"),
            "venue_id": booking.get("venue_id"),
            "venue_name": booking.get("venue_name"),
            "team_name": booking.get("team_name"),
            "game_master_id": game_master.get("game_master_id"),
            "game_master_name": game_master.get("name"),
            "players_count": booking.get("players_count"),
            "started_at": self._iso(played),
            "ended_at": self._iso(played + timedelta(minutes=time_used)),
            "duration_minutes": duration,
            "time_used_minutes": time_used,
            "time_remaining_minutes": max(0, duration - time_used),
            "escaped": escaped,
            "outcome": "escaped" if escaped else random.choice(["time_up", "gave_up", "technical_pause"]),
            "completion_percent": 100 if escaped else random.randint(35, 95),
            "puzzles_solved": random.randint(3, 16),
            "clues_found": random.randint(2, 14),
            "hints_used": hints_used,
            "hints_remaining": max(0, int(booking.get("hints_available", 3)) - hints_used),
            "first_hint_minute": random.randint(5, max(6, duration // 2)) if hints_used else None,
            "lock_errors_count": random.randint(0, 8),
            "damage_reported": random.choice([False, False, False, True]),
            "cleaning_minutes": random.choice([5, 10, 15, 20, 30]),
            "reset_required": random.choice([True, True, True, False]),
            "reset_completed_by": self._person(),
            "incident_occurred": random.choice([False, False, False, True]),
            "incident_description": random.choice([None, None, None, "Prop broke during play", "Loud thunder effect startled guest", "Door handle loose", "Guest felt claustrophobic", "Minor scrape"]) if random.random() < 0.1 else None,
            "team_photo_taken": random.choice([True, True, False]),
            "photo_sold": random.choice([True, False]) if random.random() < 0.3 else False,
            "player_rating": random.randint(3, 5) if random.random() < 0.45 else None,
            "team_mood": random.choice(["excited", "happy", "frustrated", "neutral"]) if escaped else random.choice(["determined", "frustrated", "laughing", "disappointed"]),
            "notes": random.choice(["", "Team worked well together", "Escaped with 2 minutes left", "Needed extra hints", "Technical reset needed", "Great first-time group", "Young team needed encouragement"]),
            "status": status or ("completed" if played < self._now() - timedelta(hours=1) else random.choice(["in_progress", "completed", "completed", "aborted"])),
        }

    @keyword("Generate Escape Room Hint Log")
    def generate_escape_room_hint_log(self, session=None, hint_number=None, hints_count=None, status=None):
        """Generates a hint delivery log for an escape-room session.

        Arguments:
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.
        - ``hint_number`` (default ``None``): Optional hint number value; the default or a generated value is used when omitted.
        - ``hints_count`` (default ``None``): Optional number of hints items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``hint_log_id``, ``log_number``, ``session_id``, ``session_number``, ``booking_reference``, ``room_name``, ``team_name``, ``game_master_name``, ``hint_number``, ``hints_total_allowed``, ``delivered_at``, ``elapsed_minutes``, ``hint_type``, ``trigger``, ``puzzle_hint_for``, ``hint_text``, ``hint_given_by``, ``team_response``, ``time_saved_minutes``, ``revealed_directly``, ``penalty_minutes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Escape Room Hint Log |
        """
        session = session or self.generate_escape_room_session()
        number = int(hint_number) if hint_number is not None else random.randint(1, 3)
        delivered = self._now() - timedelta(minutes=random.randint(1, 80))
        return {
            "hint_log_id": f"eshl_{secrets.token_hex(4)}",
            "log_number": f"HL-{random.randint(100000, 999999)}",
            "session_id": session.get("session_id"),
            "session_number": session.get("session_number"),
            "booking_reference": session.get("booking_reference"),
            "room_name": session.get("room_name"),
            "team_name": session.get("team_name"),
            "game_master_name": session.get("game_master_name"),
            "hint_number": number,
            "hints_total_allowed": random.randint(3, 5),
            "delivered_at": self._iso(delivered),
            "elapsed_minutes": random.randint(3, 80),
            "hint_type": random.choice(self.HINT_TYPES),
            "trigger": random.choice(["Team requested", "Team requested", "Game Master observed stall", "Milestone time", "Player stuck on lock"]),
            "puzzle_hint_for": random.choice(["Opening lock", "Bookshelf puzzle", "Safe combination", "Hidden compartment", "TV password", "Key location", "UV message", "Laser grid", "Final door"]),
            "hint_text": random.choice(["Check under the table", "Listen to the radio message again", "The painting is crooked", "Try the date on the newspaper", "Look behind the mirror", "Count the candles", "The symbols match the map", "Use the UV light near the desk"]),
            "hint_given_by": self._person(),
            "team_response": random.choice(["Solved quickly", "Still stuck", "Asked for another hint", "Understood", "Ignored clue"]),
            "time_saved_minutes": random.randint(1, 15),
            "revealed_directly": random.choice([False, False, True]),
            "penalty_minutes": random.choice([0, 0, 1, 2, 5]),
            "status": status or random.choice(["delivered", "delivered", "delivered", "pending", "cancelled"]),
            "notes": random.choice(["", "Team was close", "Needed physical pointer", "Solved immediately after hint", "Game master stayed in room"]),
        }

    @keyword("Generate Escape Room Review")
    def generate_escape_room_review(self, room=None, team_name=None, rating=None):
        """Generates an escape-room review with ratings, comment, escape outcome, photos and response.

        Arguments:
        - ``room`` (default ``None``): Optional room/space name override.
        - ``team_name`` (default ``None``): Optional team name override; a realistic value is chosen when omitted.
        - ``rating`` (default ``None``): Optional review/test rating override.

        Returns:
        Dictionary with keys: ``review_id``, ``room_id``, ``room_name``, ``venue_id``, ``venue_name``, ``theme``, ``team_name``, ``player_name``, ``rating``, ``puzzle_rating``, ``gm_rating``, ``difficulty_rating``, ``atmosphere_rating``, ``value_rating``, ``comment``, ``escaped``, ``would_recommend``, ``would_return``, ``group_size``, ``photos_shared``, ``verified_visit``, ``helpful_count``, ``reply_needed``, ``venue_response``, ``created_at``, ``status``.

        Example:
        | ${result}= | Generate Escape Room Review |
        """
        room = room or self.generate_escape_room()
        team_name = team_name or random.choice(self.TEAM_NAMES)
        rating = int(rating) if rating is not None else random.choice([2, 3, 4, 4, 5, 5, 5])
        comments = {
            1: ["Room was not working properly and staff were late.", "Very disappointing experience."],
            2: ["Puzzles were confusing and too dark.", "Decent room but a few props broken."],
            3: ["Fun room, though some puzzles felt unfair.", "Good experience but a bit pricey."],
            4: ["Really fun room and great game master!", "Challenging but fair clues.", "Great for a group of friends!"],
            5: ["Best escape room in the city!", "Amazing decor and clever puzzles!", "We escaped and had a blast!"],
        }
        return {
            "review_id": f"esrv_{secrets.token_hex(4)}",
            "room_id": room.get("room_id"),
            "room_name": room.get("name"),
            "venue_id": room.get("venue_id"),
            "venue_name": room.get("venue_name"),
            "theme": room.get("theme"),
            "team_name": team_name,
            "player_name": self._person(),
            "rating": rating,
            "puzzle_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "gm_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "difficulty_rating": random.choice(["Too easy", "Just right", "Challenging", "Very hard"]),
            "atmosphere_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "value_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "comment": random.choice(comments.get(rating, comments[4])),
            "escaped": rating >= 3 and random.choice([True, False]),
            "would_recommend": rating >= 4,
            "would_return": rating >= 3,
            "group_size": random.randint(2, 10),
            "photos_shared": random.randint(0, 5),
            "verified_visit": random.choice([True, True, False]),
            "helpful_count": random.randint(0, 120),
            "reply_needed": rating <= 2,
            "venue_response": random.choice([None, None, "Thank you for playing!", "We are glad you had fun!", "Sorry about the issue - please contact us."]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 120))),
            "status": random.choice(["published", "published", "published", "pending_moderation", "hidden"]),
        }

    @keyword("Generate Escape Room Maintenance")
    def generate_escape_room_maintenance(self, room=None, days_from_now=None, status=None):
        """Generates an escape-room maintenance record with tasks, props, technician, downtime and status.

        Arguments:
        - ``room`` (default ``None``): Optional room/space name override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``work_order_number``, ``room_id``, ``room_name``, ``venue_id``, ``venue_name``, ``maintenance_type``, ``scheduled_date``, ``scheduled_time``, ``duration_hours``, ``technician``, ``tasks``, ``tasks_count``, ``props_replaced``, ``props_cost``, ``labor_cost``, ``total_cost``, ``downtime_hours``, ``room_closed``, ``safety_check_passed``, ``test_game_completed``, ``issues_found``, ``follow_up_required``, ``follow_up_date``, ``technician_notes``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Escape Room Maintenance |
        """
        room = room or self.generate_escape_room()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, -2, 0, 1, 2, 3, 7, 14]))
        hours = round(random.uniform(0.5, 6), 1)
        tasks = random.sample(["Check all locks", "Replace batteries", "Test sensors", "Fix props", "Repaint walls", "Clean room", "Check emergency exit", "Replace light bulbs", "Test smoke effects", "Inspect wiring", "Check clue envelopes", "Test camera feed"], k=random.randint(2, 5))
        props_cost = round(random.uniform(0, 1800), 2)
        labor_cost = round(hours * random.uniform(80, 250), 2)
        total_cost = round(props_cost + labor_cost, 2)
        return {
            "maintenance_id": f"esm_{secrets.token_hex(4)}",
            "work_order_number": f"EMO-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "room_id": room.get("room_id"),
            "room_name": room.get("name"),
            "venue_id": room.get("venue_id"),
            "venue_name": room.get("venue_name"),
            "maintenance_type": random.choice(self.MAINTENANCE_TYPES),
            "scheduled_date": day.isoformat(),
            "scheduled_time": random.choice(["08:00", "09:00", "10:00", "11:00", "22:00", "23:00"]),
            "duration_hours": hours,
            "technician": self._person(),
            "tasks": tasks,
            "tasks_count": len(tasks),
            "props_replaced": random.sample(["Padlock", "LED strip", "Sensor", "Speaker", "Keypad", "Radio", "Battery pack", "Door handle", "Magnet", "Puzzle board", "UV flashlight"], k=random.randint(0, 3)),
            "props_cost": props_cost,
            "labor_cost": labor_cost,
            "total_cost": total_cost,
            "downtime_hours": round(hours * random.uniform(1.0, 1.5), 1),
            "room_closed": random.choice([True, True, True, False]),
            "safety_check_passed": random.choice([True, True, False]),
            "test_game_completed": random.choice([True, True, False]),
            "issues_found": random.sample(["Sticky lock", "Dead battery", "Loose cable", "Broken prop", "Dim lighting", "Sensor delay", "None"], k=random.randint(1, 2)),
            "follow_up_required": random.choice([False, False, True]),
            "follow_up_date": (day + timedelta(days=random.choice([3, 7, 14]))).isoformat() if random.random() < 0.35 else None,
            "technician_notes": random.choice(["", "All locks reset and tested", "Replaced door sensor", "Room ready for bookings", "Need to order replacement prop", "Lighting replaced"]),
            "currency": "SAR",
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "completed", "needs_parts", "cancelled"]),
            "notes": random.choice(["", "Before weekend bookings", "Urgent repair", "Routine reset", "Room stayed closed until afternoon"]),
        }
