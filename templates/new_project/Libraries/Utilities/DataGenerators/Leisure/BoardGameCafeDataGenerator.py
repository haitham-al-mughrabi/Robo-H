import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BoardGameCafeDataGenerator:
    """
    Robot Framework library for board-game cafe test data: cafes, game libraries,
    tables, players, bookings, rentals, events, memberships and invoices.

    Every generator accepts optional explicit values plus an ``overrides``
    dictionary so callers can customize any returned field.

    Examples:
    | ${cafe}= | Generate Board Game Cafe | city=Riyadh |
    | ${game}= | Generate Board Game | cafe=${cafe} | category=Strategy |
    | ${booking}= | Generate Board Game Table Booking | cafe=${cafe} | hours=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GAME_TITLES = ["Catan", "Ticket to Ride", "Codenames", "Azul", "Splendor", "Wingspan", "7 Wonders", "Dixit", "Carcassonne", "Terraforming Mars", "Gloomhaven", "Scrabble", "Monopoly", "Root", "Everdell", "Brass: Birmingham", "Scythe", "Patchwork", "King of Tokyo", "The Crew"]
    CATEGORIES = ["Strategy", "Party", "Family", "Cooperative", "Card", "War", "Puzzle", "RPG", "Abstract", "Trivia"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CAFE_NAMES = ["Meeple House", "Dice & Brew", "Tabletop Haven", "The Boardroom Cafe", "Roll & Play", "Catan Corner", "Game Night Riyadh", "Pawn & Pint"]
    TABLE_TYPES = ["Standard", "Large Group", "Private Room", "Bar Table", "Outdoor Terrace", "Family Booth"]
    MEMBERSHIP_TIERS = {"Guest": 0.0, "Regular": 59.0, "Collector": 129.0, "VIP": 249.0}
    EVENT_TYPES = ["Tournament", "Game Night", "Trivia Night", "RPG One-Shot", "Painting Workshop", "Kids Party", "Launch Party"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "completed", "completed", "cancelled", "no_show"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BoardGameCafeDataGenerator.FIRST_NAMES)} {random.choice(BoardGameCafeDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Board Game Categories")
    def get_board_game_categories(self):
        """Returns supported board-game categories.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Board Game Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Get Board Game Titles")
    def get_board_game_titles(self):
        """Returns supported board-game titles for the demo library.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Board Game Titles |
        """
        return list(self.GAME_TITLES)

    @keyword("Generate Board Game Cafe")
    def generate_board_game_cafe(self, name=None, city=None, status=None, overrides=None):
        """Generates a board-game cafe with tables, library size, pricing and services.
        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``cafe_id``, ``cafe_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``tables_count``, ``game_titles_count``, ``game_library``, ``categories``, ``max_capacity``, ``hourly_rate``, ``day_pass_price``, ``private_room_rate``, ``membership_fee_regular``, ``membership_fee_collector``, ``member_hourly_discount_percent``, ``snack_menu``, ``coffee_bar``, ``private_rooms``, ``event_hosting``, ``game_library_rentals``, ``game_sales``, ``beginner_sessions``, ``staff_count``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Board Game Cafe |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CAFE_NAMES)} {city}"
        tables_count = random.randint(8, 45)
        hourly_rate = round(random.uniform(25, 75), 2)
        day_pass = round(hourly_rate * random.uniform(2.5, 4.0), 2)
        record = {
            "cafe_id": f"bgc_{secrets.token_hex(4)}",
            "cafe_code": f"BGC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"play_{secrets.token_hex(3)}@boardgamecafe.example.sa",
            "website": f"https://www.meeple_{secrets.token_hex(2)}.example.sa",
            "tables_count": tables_count,
            "game_titles_count": random.randint(120, 1500),
            "game_library": random.sample(self.GAME_TITLES, k=random.randint(4, 9)),
            "categories": random.sample(self.CATEGORIES, k=random.randint(3, 7)),
            "max_capacity": tables_count * random.randint(4, 8),
            "hourly_rate": hourly_rate,
            "day_pass_price": day_pass,
            "private_room_rate": round(hourly_rate * random.uniform(1.6, 2.5), 2),
            "membership_fee_regular": self.MEMBERSHIP_TIERS["Regular"],
            "membership_fee_collector": self.MEMBERSHIP_TIERS["Collector"],
            "member_hourly_discount_percent": random.choice([10, 15, 20, 25]),
            "snack_menu": random.choice([True, True, False]),
            "coffee_bar": random.choice([True, True, False]),
            "private_rooms": random.randint(0, 4),
            "event_hosting": random.choice([True, True, False]),
            "game_library_rentals": True,
            "game_sales": random.choice([True, False]),
            "beginner_sessions": random.choice([True, True, False]),
            "staff_count": random.randint(4, 30),
            "opening_hours": random.choice(["10:00-00:00", "12:00-01:00", "14:00-02:00", "09:00-23:00"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(20, 3000),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Large party bookings available", "Weekend tournaments", "Family friendly", "Late night sessions"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Board Game")
    def generate_board_game(self, cafe=None, title=None, category=None, players_min=None, players_max=None, status=None, overrides=None):
        """Generates a board game copy with players, play time, condition and shelf details.
        Arguments:
        - ``cafe`` (default ``None``): Optional cafe value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``category`` (default ``None``): Category value override.
        - ``players_min`` (default ``None``): Optional players min value; the default or a generated value is used when omitted.
        - ``players_max`` (default ``None``): Optional players max value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``game_id``, ``game_code``, ``cafe_id``, ``cafe_name``, ``title``, ``category``, ``publisher``, ``players_min``, ``players_max``, ``recommended_age``, ``play_time_minutes``, ``complexity``, ``replace_price``, ``copies_total``, ``copies_available``, ``condition``, ``shelf_location``, ``barcode``, ``language``, ``sleeved``, ``expansion``, ``cafe``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Board Game |
        """
        cafe = cafe or self.generate_board_game_cafe()
        title = title or random.choice(self.GAME_TITLES)
        category = category or random.choice(self.CATEGORIES)
        pmin = int(players_min) if players_min is not None else random.randint(2, 4)
        pmax = int(players_max) if players_max is not None else max(pmin, random.randint(pmin, 8))
        copies = random.randint(1, 6)
        record = {
            "game_id": f"bgg_{secrets.token_hex(4)}",
            "game_code": f"GAME-{random.randint(1000, 9999)}",
            "cafe_id": cafe.get("cafe_id"),
            "cafe_name": cafe.get("name"),
            "title": title,
            "category": category,
            "publisher": random.choice(["Asmodee", "Z-Man Games", "Days of Wonder", "Stonemaier Games", "CMYK", "Local Publisher"]),
            "players_min": pmin,
            "players_max": pmax,
            "recommended_age": random.choice([8, 10, 12, 14, 16]),
            "play_time_minutes": random.choice([20, 30, 45, 60, 90, 120, 180]),
            "complexity": random.choice(["Light", "Medium", "Medium", "Heavy"]),
            "replace_price": round(random.uniform(80, 480), 2),
            "copies_total": copies,
            "copies_available": random.randint(0, copies),
            "condition": random.choice(["New", "Good", "Good", "Worn", "Replace soon"]),
            "shelf_location": f"Shelf {random.randint(1, 20)}-{random.choice('ABCD')}",
            "barcode": f"BG-{random.randint(100000000000, 999999999999)}",
            "language": random.choice(["Arabic", "English", "Arabic/English"]),
            "sleeved": random.choice([True, True, False]),
            "expansion": random.choice([False, False, True]),
            "cafe": cafe,
            "status": status or random.choice(["available", "available", "available", "on_table", "maintenance", "missing_parts"]),
            "notes": random.choice(["", "Popular with groups", "Beginner friendly", "Requires table space", "New arrival"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Board Game Table")
    def generate_board_game_table(self, cafe=None, table_type=None, seats=None, status=None, overrides=None):
        """Generates a table inside a board-game cafe with seats and hourly rate.
        Arguments:
        - ``cafe`` (default ``None``): Optional cafe value; the default or a generated value is used when omitted.
        - ``table_type`` (default ``None``): Optional table type override; a realistic value is chosen when omitted.
        - ``seats`` (default ``None``): Optional seats value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``table_id``, ``table_number``, ``cafe_id``, ``cafe_name``, ``table_type``, ``seats``, ``floor``, ``location``, ``features``, ``hourly_rate``, ``available``, ``reservable``, ``cafe``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Board Game Table |
        """
        cafe = cafe or self.generate_board_game_cafe()
        table_type = table_type or random.choice(self.TABLE_TYPES)
        seats = int(seats) if seats is not None else random.randint(2, 12)
        hour_rate = round(float(cafe.get("hourly_rate", 45.0)) * random.uniform(0.8, 1.5), 2)
        record = {
            "table_id": f"bgt_{secrets.token_hex(4)}",
            "table_number": f"T-{random.randint(1, 99)}",
            "cafe_id": cafe.get("cafe_id"),
            "cafe_name": cafe.get("name"),
            "table_type": table_type,
            "seats": seats,
            "floor": random.choice(["Ground", "Mezzanine", "Upper", "Terrace"]),
            "location": random.choice(["Window", "Center", "Corner", "Private room", "Outdoor"]),
            "features": random.sample(["Power sockets", "USB charging", "Overhead lamp", "Privacy screen", "Large surface", "Accessible"], k=random.randint(1, 4)),
            "hourly_rate": hour_rate,
            "available": random.choice([True, True, True, False]),
            "reservable": True,
            "cafe": cafe,
            "status": status or random.choice(["available", "available", "reserved", "occupied", "cleaning", "maintenance"]),
            "notes": random.choice(["", "Best for 4 players", "Great for long sessions", "Near coffee bar"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Board Game Player")
    def generate_board_game_player(self, name=None, city=None, tier=None, status=None, overrides=None):
        """Generates a board-game cafe player profile with membership and preferences.
        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``name``, ``email``, ``phone``, ``city``, ``membership_tier``, ``favorite_category``, ``favorite_game``, ``games_played``, ``hours_played``, ``loyalty_points``, ``member_discount_percent``, ``prefers_cooperative``, ``joined_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Board Game Player |
        """
        city = city or random.choice(self.CITIES)
        name = name or self._person()
        tier = tier or random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        points = random.randint(0, 5000)
        record = {
            "player_id": f"bgp_{secrets.token_hex(4)}",
            "player_code": f"PL-{random.randint(10000, 99999)}",
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@player.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "membership_tier": tier,
            "favorite_category": random.choice(self.CATEGORIES),
            "favorite_game": random.choice(self.GAME_TITLES),
            "games_played": random.randint(0, 300),
            "hours_played": random.randint(0, 800),
            "loyalty_points": points,
            "member_discount_percent": 0 if tier == "Guest" else random.choice([10, 15, 20, 25]),
            "prefers_cooperative": random.choice([True, False]),
            "joined_date": (self._now().date() - timedelta(days=random.randint(1, 900))).isoformat(),
            "status": status or random.choice(["active", "active", "active", "inactive", "vip"]),
            "notes": random.choice(["", "Loves heavy strategy", "Plays with family", "Regular tournament player"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Board Game Table Booking")
    def generate_board_game_table_booking(self, cafe=None, player=None, table=None, game=None, party_size=None, hours=None, days_from_now=None, status=None, overrides=None):
        """Generates a table booking with dynamic time slot, party size and reconciled total.
        Arguments:
        - ``cafe`` (default ``None``): Optional cafe value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``table`` (default ``None``): Optional table value; the default or a generated value is used when omitted.
        - ``game`` (default ``None``): Optional game value; the default or a generated value is used when omitted.
        - ``party_size`` (default ``None``): Optional party size value; the default or a generated value is used when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``cafe_id``, ``cafe_name``, ``player_id``, ``player_name``, ``table_id``, ``table_number``, ``game_id``, ``game_title``, ``party_size``, ``booking_date``, ``start_at``, ``end_at``, ``duration_hours``, ``hourly_rate``, ``subtotal``, ``member_discount_percent``, ``discount_amount``, ``total``, ``currency``, ``payment_method``, ``checked_in_at``, ``cafe``, ``player``, ``table``, ``game``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Board Game Table Booking |
        """
        cafe = cafe or self.generate_board_game_cafe()
        player = player or self.generate_board_game_player(city=cafe.get("city"))
        table = table or self.generate_board_game_table(cafe=cafe)
        game = game or self.generate_board_game(cafe=cafe)
        party = int(party_size) if party_size is not None else random.randint(2, min(int(table.get("seats", 6)), 10))
        duration = float(hours) if hours is not None else random.choice([1, 1.5, 2, 2.5, 3, 4])
        day = self._date_from_days(days_from_now)
        start_hour = random.randint(11, 21)
        start = datetime(day.year, day.month, day.day, start_hour, random.choice([0, 30]), tzinfo=timezone.utc)
        end = start + timedelta(hours=duration)
        subtotal = round(float(table.get("hourly_rate", 45.0)) * duration, 2)
        discount_pct = float(player.get("member_discount_percent", 0) or 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        total = round(subtotal - discount, 2)
        record = {
            "booking_id": f"bgb_{secrets.token_hex(4)}",
            "booking_reference": f"BGB-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "cafe_id": cafe.get("cafe_id"),
            "cafe_name": cafe.get("name"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "table_id": table.get("table_id"),
            "table_number": table.get("table_number"),
            "game_id": game.get("game_id"),
            "game_title": game.get("title"),
            "party_size": party,
            "booking_date": day.isoformat(),
            "start_at": self._iso(start),
            "end_at": self._iso(end),
            "duration_hours": duration,
            "hourly_rate": float(table.get("hourly_rate", 45.0)),
            "subtotal": subtotal,
            "member_discount_percent": discount_pct,
            "discount_amount": discount,
            "total": total,
            "currency": cafe.get("currency", "SAR"),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Online"]),
            "checked_in_at": self._iso(start + timedelta(minutes=random.randint(0, 15))) if (status or "") == "checked_in" else None,
            "cafe": cafe,
            "player": player,
            "table": table,
            "game": game,
            "status": status or random.choice(self.BOOKING_STATUSES),
            "notes": random.choice(["", "Birthday booking", "Quiet table requested", "Extra chairs requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Board Game Rental")
    def generate_board_game_rental(self, cafe=None, player=None, game=None, hours=None, status=None, overrides=None):
        """Generates a game rental with fee, deposit, due time and late fee.
        Arguments:
        - ``cafe`` (default ``None``): Optional cafe value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``game`` (default ``None``): Optional game value; the default or a generated value is used when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``cafe_id``, ``player_id``, ``player_name``, ``game_id``, ``game_title``, ``rental_hours``, ``rental_fee``, ``deposit``, ``late_hours``, ``late_fee``, ``returned``, ``started_at``, ``due_at``, ``returned_at``, ``currency``, ``cafe``, ``player``, ``game``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Board Game Rental |
        """
        cafe = cafe or self.generate_board_game_cafe()
        player = player or self.generate_board_game_player(city=cafe.get("city"))
        game = game or self.generate_board_game(cafe=cafe)
        duration = float(hours) if hours is not None else random.choice([2, 4, 6, 12, 24])
        fee = round(max(5.0, float(game.get("replace_price", 150.0)) * 0.04) * duration, 2)
        deposit = round(float(game.get("replace_price", 150.0)) * random.uniform(0.4, 0.8), 2)
        started = self._now()
        due = started + timedelta(hours=duration)
        returned = (status or "").lower() in ("returned", "completed")
        late_hours = random.randint(0, 5) if (status or "").lower() == "late" else 0
        late_fee = round(late_hours * 15.0, 2)
        record = {
            "rental_id": f"bgr_{secrets.token_hex(4)}",
            "rental_code": f"RENT-{random.randint(10000, 99999)}",
            "cafe_id": cafe.get("cafe_id"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "game_id": game.get("game_id"),
            "game_title": game.get("title"),
            "rental_hours": duration,
            "rental_fee": fee,
            "deposit": deposit,
            "late_hours": late_hours,
            "late_fee": late_fee,
            "returned": returned,
            "started_at": self._iso(started),
            "due_at": self._iso(due),
            "returned_at": self._iso(due - timedelta(hours=random.randint(0, 2))) if returned else None,
            "currency": cafe.get("currency", "SAR"),
            "cafe": cafe,
            "player": player,
            "game": game,
            "status": status or random.choice(["active", "active", "returned", "returned", "late", "lost", "cancelled"]),
            "notes": random.choice(["", "Components checked", "Sleeved copy", "Deposit refunded on return"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Board Game Event")
    def generate_board_game_event(self, cafe=None, event_type=None, capacity=None, days_from_now=None, status=None, overrides=None):
        """Generates a board-game event with schedule, capacity and entry fee.
        Arguments:
        - ``cafe`` (default ``None``): Optional cafe value; the default or a generated value is used when omitted.
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``cafe_id``, ``cafe_name``, ``title``, ``event_type``, ``game_title``, ``date``, ``start_time``, ``duration_hours``, ``host_name``, ``capacity``, ``registered_count``, ``entry_fee``, ``prizes``, ``snack_included``, ``age_min``, ``cafe``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Board Game Event |
        """
        cafe = cafe or self.generate_board_game_cafe()
        event_type = event_type or random.choice(self.EVENT_TYPES)
        day = self._date_from_days(days_from_now)
        cap = int(capacity) if capacity is not None else random.randint(12, 80)
        entry_fee = 0.0 if event_type in ("Game Night", "Launch Party") else round(random.uniform(25, 150), 2)
        record = {
            "event_id": f"bge_{secrets.token_hex(4)}",
            "event_code": f"EV-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "cafe_id": cafe.get("cafe_id"),
            "cafe_name": cafe.get("name"),
            "title": f"{event_type}: {random.choice(self.GAME_TITLES)}",
            "event_type": event_type,
            "game_title": random.choice(self.GAME_TITLES),
            "date": day.isoformat(),
            "start_time": random.choice(["16:00", "17:00", "18:00", "19:00", "20:00"]),
            "duration_hours": random.choice([2, 3, 4, 6]),
            "host_name": self._person(),
            "capacity": cap,
            "registered_count": random.randint(0, cap),
            "entry_fee": entry_fee,
            "prizes": event_type in ("Tournament", "Trivia Night"),
            "snack_included": random.choice([True, False]),
            "age_min": random.choice([10, 12, 14, 16, 18]),
            "cafe": cafe,
            "currency": cafe.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Bring your own copy allowed", "Beginner welcome", "Team event", "Prizes for top 4"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Board Game Membership")
    def generate_board_game_membership(self, cafe=None, player=None, tier=None, months=None, status=None, overrides=None):
        """Generates a membership record with tier fee, discount and validity dates.
        Arguments:
        - ``cafe`` (default ``None``): Optional cafe value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``cafe_id``, ``cafe_name``, ``player_id``, ``player_name``, ``tier``, ``months``, ``monthly_fee``, ``total_fee``, ``discount_percent``, ``free_session_hours``, ``start_date``, ``end_date``, ``auto_renew``, ``currency``, ``cafe``, ``player``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Board Game Membership |
        """
        cafe = cafe or self.generate_board_game_cafe()
        player = player or self.generate_board_game_player(city=cafe.get("city"))
        tier = tier or random.choice(["Regular", "Collector", "VIP"])
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Regular"
        duration = int(months) if months is not None else random.choice([1, 3, 6, 12])
        monthly = self.MEMBERSHIP_TIERS[tier]
        if tier == "VIP":
            monthly = 249.0
        start = self._now().date()
        end = start + timedelta(days=duration * 30)
        record = {
            "membership_id": f"bgm_{secrets.token_hex(4)}",
            "membership_number": f"MEM-{random.randint(100000, 999999)}",
            "cafe_id": cafe.get("cafe_id"),
            "cafe_name": cafe.get("name"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "tier": tier,
            "months": duration,
            "monthly_fee": monthly,
            "total_fee": round(monthly * duration, 2),
            "discount_percent": {"Regular": 10, "Collector": 15, "VIP": 25}.get(tier, 0),
            "free_session_hours": {"Regular": 2, "Collector": 4, "VIP": 8}.get(tier, 0),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "auto_renew": random.choice([True, True, False]),
            "currency": cafe.get("currency", "SAR"),
            "cafe": cafe,
            "player": player,
            "status": status or random.choice(["active", "active", "active", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Includes game library discounts", "Priority event registration", "Free locker"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Board Game Cafe Invoice")
    def generate_board_game_cafe_invoice(self, cafe=None, booking=None, rental=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled invoice from a booking, rental and/or membership.
        Arguments:
        - ``cafe`` (default ``None``): Optional cafe value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``rental`` (default ``None``): Optional storage rental dictionary used to link fields.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``cafe_id``, ``cafe_name``, ``line_items``, ``subtotal``, ``booking_member_discount``, ``extra_discount_percent``, ``extra_discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``cafe``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Board Game Cafe Invoice |
        """
        cafe = cafe or self.generate_board_game_cafe()
        items = []
        if booking:
            items.append({"description": f"Table {booking.get('table_number', '')} booking ({booking.get('duration_hours', 1)}h)", "quantity": 1, "unit_price": float(booking.get("subtotal", 0.0))})
            booking_discount = float(booking.get("discount_amount", 0.0) or 0.0)
        else:
            booking_discount = 0.0
        if rental:
            items.append({"description": f"Game rental: {rental.get('game_title', '')}", "quantity": 1, "unit_price": float(rental.get("rental_fee", 0.0)) + float(rental.get("late_fee", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("total_fee", 0.0))})
        if not items:
            items.append({"description": "Board-game session day pass", "quantity": 1, "unit_price": float(cafe.get("day_pass_price", 0.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        extra_discount = round(subtotal * extra_discount_pct / 100.0, 2)
        vat = round((subtotal + booking_discount - extra_discount) * 0.15, 2)
        total = round(subtotal + booking_discount - extra_discount + vat, 2)
        record = {
            "invoice_id": f"bgi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-BGC-{random.randint(100000, 999999)}",
            "cafe_id": cafe.get("cafe_id"),
            "cafe_name": cafe.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "booking_member_discount": round(booking_discount, 2),
            "extra_discount_percent": extra_discount_pct,
            "extra_discount_amount": extra_discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": total,
            "currency": cafe.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Bank Transfer"]),
            "cafe": cafe,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Thank you for playing", "VAT included", "Member discount applied"]),
        }
        return self._merge_overrides(record, overrides)
