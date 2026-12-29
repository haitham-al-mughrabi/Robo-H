import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class KaraokeBarDataGenerator:
    """
    Robot Framework library for karaoke-bar test data: karaoke bars, rooms,
    customers, session bookings, song requests, drink orders, memberships and
    reviews.

    Examples:
    | ${bar}= | Generate Karaoke Bar | city=Riyadh |
    | ${room}= | Generate Karaoke Room | bar=${bar} |
    | ${session}= | Generate Karaoke Session Booking | bar=${bar} | room=${room} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SONG_GENRES = ["Arabic Pop", "Arabic Classical", "Gulf Folk", "Khaliji", "Egyptian Pop", "English Pop", "Rock", "R&B", "Hip-Hop", "Ballads", "Jazz", "Country", "Latin", "K-Pop", "Indian", "Filipino", "French", "Turkish", "Anime", "Musicals"]
    ROOM_TYPES = ["Standard Room", "Small Room", "Medium Room", "Large Room", "VIP Room", "Super VIP", "Couple Room", "Family Room", "Party Hall", "Private Suite"]
    CUSTOMER_TYPES = ["Walk-in", "Regular", "VIP Member", "Birthday Group", "Corporate Group", "Family Group", "Tourist", "Student"]
    SESSION_TYPES = ["Open Session", "Private Room", "Birthday Party", "Corporate Event", "Ladies Night", "Karaoke Contest", "Open Mic", "Date Night", "Family Night", "VIP Night"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "active", "completed", "completed", "completed", "cancelled", "no_show", "rescheduled"]
    MEMBERSHIP_TIERS = ["Basic", "Silver", "Gold", "VIP", "Student", "Couple", "Family", "Super Star"]
    DRINK_ITEMS = ["Soft Drink", "Water", "Fresh Juice", "Mint Lemonade", "Karak Tea", "Americano", "Cappuccino", "Milkshake", "Mocktail", "Popcorn", "Chicken Wings", "Nachos", "Fries", "Fruit Platter", "Cheesecake", "Hummus Platter"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    BAR_NAMES = ["Star Voice Karaoke", "Sing City", "The Karaoke Lounge", "Melody Room", "Voice Box", "Golden Mic", "Echo Karaoke", "Stage Night"]
    SONG_TITLES = ["Layali", "Habibi", "Riyadh Nights", "Heartbeat", "Sing It Loud", "Golden Voice", "Dreams", "Moonlight", "One More Time", "Shine On", "The Show", "Stay With Me", "Ya Lail", "My Way", "Perfect", "Hello"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(KaraokeBarDataGenerator.FIRST_NAMES)} {random.choice(KaraokeBarDataGenerator.LAST_NAMES)}"

    @keyword("Get Karaoke Song Genres")
    def get_karaoke_song_genres(self):
        """Returns supported karaoke song genres.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Karaoke Song Genres |
        """
        return list(self.SONG_GENRES)

    @keyword("Get Karaoke Room Types")
    def get_karaoke_room_types(self):
        """Returns supported karaoke room types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Karaoke Room Types |
        """
        return list(self.ROOM_TYPES)

    @keyword("Generate Karaoke Bar")
    def generate_karaoke_bar(self, name=None, city=None, status=None):
        """Generates a karaoke bar with rooms, stages, equipment, song catalog, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``bar_id``, ``bar_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``instagram_handle``, ``opened_year``, ``area_sqm``, ``rooms_count``, ``room_types``, ``vip_rooms``, ``korean_rooms``, ``main_stage``, ``open_mic_stage``, ``stage_capacity``, ``microphones_count``, ``wireless_microphones``, ``touch_screen_kiosks``, ``tablet_song_selector``, ``song_catalog_count``, ``song_languages``, ``genres``, ``sound_system``, ``lighting``, ``smoke_machine``, ``recording_service``, ``private_rooms_soundproof``, ``room_service``, ``bar``, ``kitchen``, ``snack_menu``, ``free_popcorn``, ``birthday_packages``, ``hourly_rate_standard``, ``hourly_rate_vip``, ``hourly_rate_large``, ``per_person_minimum``, ``birthday_package_price``, ``currency``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``wheelchair_accessible``, ``parking_spaces``, ``staff_count``, ``opposite_gender_allowed``, ``family_friendly``, ``age_policy``, ``opening_hours``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karaoke Bar |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.BAR_NAMES)} {city}"
        rooms = random.randint(3, 30)
        return {
            "bar_id": f"kbar_{secrets.token_hex(4)}",
            "bar_code": f"KB-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@karaoke.example.sa",
            "website": f"https://www.karaoke_{secrets.token_hex(2)}.example.sa",
            "instagram_handle": f"@karaoke_{city.lower()}_{random.randint(10, 99)}",
            "opened_year": random.randint(2010, 2024),
            "area_sqm": round(random.uniform(150, 1500), 1),
            "rooms_count": rooms,
            "room_types": random.sample(self.ROOM_TYPES, k=random.randint(4, 8)),
            "vip_rooms": random.randint(0, 8),
            "korean_rooms": random.randint(0, 12),
            "main_stage": random.choice([True, True, False]),
            "open_mic_stage": random.choice([True, True, False]),
            "stage_capacity": random.randint(20, 300),
            "microphones_count": rooms * random.randint(2, 4),
            "wireless_microphones": random.choice([True, True, False]),
            "touch_screen_kiosks": random.choice([True, True, False]),
            "tablet_song_selector": random.choice([True, True, False]),
            "song_catalog_count": random.randint(3000, 60000),
            "song_languages": random.sample(["Arabic", "English", "French", "Hindi", "Urdu", "Tagalog", "Korean", "Turkish"], k=random.randint(3, 6)),
            "genres": random.sample(self.SONG_GENRES, k=random.randint(8, 14)),
            "sound_system": random.choice(["Bose Professional", "JBL", "Yamaha", "Pioneer", "Local Pro Audio"]),
            "lighting": random.choice(["Stage lights", "RGB wash", "Disco ball", "Party lights", "Mood lighting"]),
            "smoke_machine": random.choice([False, False, True]),
            "recording_service": random.choice([True, False]),
            "private_rooms_soundproof": random.choice([True, True, False]),
            "room_service": random.choice([True, True, False]),
            "bar": random.choice([False, False, True]),
            "kitchen": random.choice([True, False]),
            "snack_menu": random.choice([True, True, False]),
            "free_popcorn": random.choice([False, False, True]),
            "birthday_packages": random.choice([True, True, False]),
            "hourly_rate_standard": round(random.uniform(80, 180), 2),
            "hourly_rate_vip": round(random.uniform(250, 650), 2),
            "hourly_rate_large": round(random.uniform(150, 400), 2),
            "per_person_minimum": round(random.uniform(0, 100), 2),
            "birthday_package_price": round(random.uniform(500, 3000), 2),
            "currency": "SAR",
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([False, False, True]),
            "parking_spaces": random.randint(0, 120),
            "staff_count": random.randint(8, 80),
            "opposite_gender_allowed": random.choice([False, False, False, True]),
            "family_friendly": random.choice([False, True]),
            "age_policy": random.choice(["All ages", "16+", "18+", "21+"]),
            "opening_hours": random.choice(["18:00-02:00", "19:00-03:00", "16:00-02:00", "20:00-03:00", "17:00-01:00"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 3500),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Great sound system", "Birthday parties popular", "Huge Arabic catalog", "VIP rooms available", "Open mic Thursdays", "Late night karaoke"]),
        }

    @keyword("Generate Karaoke Room")
    def generate_karaoke_room(self, bar=None, room_type=None, status=None):
        """Generates a karaoke room with capacity, equipment, rates, theme, features and status.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``room_type`` (default ``None``): Optional room type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``room_id``, ``room_code``, ``room_number``, ``room_type``, ``bar_id``, ``bar_name``, ``city``, ``floor``, ``capacity``, ``min_guests``, ``hourly_rate``, ``minimum_spend``, ``currency``, ``microphones``, ``wireless_microphones``, ``tv_size_inch``, ``sound_system``, ``touch_kiosk``, ``tablet_selector``, ``song_catalog_count``, ``themes``, ``lighting_modes``, ``disco_ball``, ``smoke_machine``, ``recording_available``, ``soundproof``, ``air_conditioning``, ``sofa_seating``, ``standing_capacity``, ``table_service``, ``call_button``, ``accessible``, ``private_bathroom``, ``stage_present``, ``cleaned_at``, ``last_inspection_date``, ``next_inspection_date``, ``current_booking_id``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karaoke Room |
        """
        bar = bar or self.generate_karaoke_bar()
        room_type = room_type or random.choice(bar.get("room_types", self.ROOM_TYPES))
        if room_type not in self.ROOM_TYPES:
            room_type = "Standard Room"
        capacity = random.randint(2, 10) if room_type in ("Small Room", "Couple Room") else random.randint(8, 40) if room_type in ("Large Room", "Party Hall", "Private Suite") else random.randint(4, 15)
        rate = float(bar.get("hourly_rate_vip", 350)) if "VIP" in room_type or "Suite" in room_type else float(bar.get("hourly_rate_standard", 120))
        return {
            "room_id": f"krm_{secrets.token_hex(4)}",
            "room_code": f"R-{random.randint(1, 99):02d}",
            "room_number": f"{random.randint(1, 3)}{random.randint(0, 9)}{random.choice(['A', 'B', 'C'])}",
            "room_type": room_type,
            "bar_id": bar.get("bar_id"),
            "bar_name": bar.get("name"),
            "city": bar.get("city"),
            "floor": random.choice([1, 2, 3, 4]),
            "capacity": capacity,
            "min_guests": 1 if capacity <= 4 else 2 if capacity <= 10 else 4,
            "hourly_rate": round(rate, 2),
            "minimum_spend": round(float(bar.get("per_person_minimum", 0) or 0) * capacity, 2) if random.choice([False, True]) else 0.0,
            "currency": "SAR",
            "microphones": random.randint(1, 4),
            "wireless_microphones": random.choice([True, True, False]),
            "tv_size_inch": random.choice([43, 50, 55, 65, 75, 85]),
            "sound_system": random.choice(["Bose", "JBL", "Yamaha", "Sony", "Pioneer"]),
            "touch_kiosk": random.choice([True, True, False]),
            "tablet_selector": random.choice([True, True, False]),
            "song_catalog_count": int(bar.get("song_catalog_count", 20000) or 20000),
            "themes": random.sample(["Neon", "Gold", "Hollywood", "Studio", "Disco", "Minimal", "Arabic Majlis", "Concert", "Retro", "K-Pop"], k=random.randint(1, 2)),
            "lighting_modes": random.sample(["Warm", "Party", "Spotlight", "RGB", "Disco", "Romantic"], k=random.randint(2, 4)),
            "disco_ball": random.choice([False, True]),
            "smoke_machine": random.choice([False, False, True]),
            "recording_available": random.choice([True, False]),
            "soundproof": random.choice([True, True, False]),
            "air_conditioning": True,
            "sofa_seating": random.choice([True, True, False]),
            "standing_capacity": random.randint(0, 20),
            "table_service": random.choice([True, True, False]),
            "call_button": random.choice([True, True, False]),
            "accessible": random.choice([False, False, True]),
            "private_bathroom": "VIP" in room_type or "Suite" in room_type or random.choice([False, False, True]),
            "stage_present": room_type in ("Party Hall", "Private Suite") or random.choice([False, True]),
            "cleaned_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 120))),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "next_inspection_date": (date.today() + timedelta(days=random.randint(1, 30))).isoformat(),
            "current_booking_id": None,
            "status": status or random.choice(["available", "available", "available", "occupied", "occupied", "reserved", "cleaning", "maintenance"]),
            "notes": random.choice(["", "Best sound quality", "Great for birthdays", "Small cozy room", "VIP favorite", "Neon theme", "Family favorite"]),
        }

    @keyword("Generate Karaoke Customer")
    def generate_karaoke_customer(self, name=None, city=None, status=None):
        """Generates a karaoke customer with preferences, favorite songs, visits, membership and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``customer_type``, ``favorite_genre``, ``favorite_genres``, ``favorite_song``, ``favorite_song_2``, ``sings_in_languages``, ``vocal_style``, ``skill_level``, ``confidence``, ``favorite_drink``, ``favorite_snack``, ``prefers_private_room``, ``preferred_room_type``, ``preferred_time``, ``birthday``, ``visits_count``, ``last_visit_date``, ``total_spend``, ``average_spend``, ``loyalty_points``, ``has_membership``, ``membership_tier``, ``favorite_bar``, ``preferred_contact``, ``referral_source``, ``groups_usually``, ``korean_style``, ``allergies``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Karaoke Customer |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        return {
            "customer_id": f"kcus_{secrets.token_hex(4)}",
            "customer_number": f"KC-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.choice([18, 20, 22, 25, 28, 30, 35, 40, 45, 50]),
            "date_of_birth": (date.today() - timedelta(days=random.randint(18 * 365, 55 * 365))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"customer_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "customer_type": random.choice(self.CUSTOMER_TYPES),
            "favorite_genre": random.choice(self.SONG_GENRES),
            "favorite_genres": random.sample(self.SONG_GENRES, k=random.randint(2, 4)),
            "favorite_song": random.choice(self.SONG_TITLES),
            "favorite_song_2": random.choice(self.SONG_TITLES),
            "sings_in_languages": random.sample(["Arabic", "English", "French", "Hindi", "Urdu", "Tagalog", "Korean"], k=random.randint(1, 3)),
            "vocal_style": random.choice(["Powerful", "Soft", "Rocker", "Rapper", "Classic", "Opera", "Duet lover", "Shy"]),
            "skill_level": random.choice(["Beginner", "Beginner", "Intermediate", "Advanced", "Star"]),
            "confidence": random.choice(["Shy", "Confident", "Needs warm-up", "Loves attention"]),
            "favorite_drink": random.choice(self.DRINK_ITEMS),
            "favorite_snack": random.choice(self.DRINK_ITEMS),
            "prefers_private_room": random.choice([False, True]),
            "preferred_room_type": random.choice(self.ROOM_TYPES),
            "preferred_time": random.choice(["Evening", "Late Night", "Weekend", "Weekday"]),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "visits_count": random.randint(1, 100),
            "last_visit_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "total_spend": round(random.uniform(0, 18000), 2),
            "average_spend": round(random.uniform(60, 400), 2),
            "loyalty_points": random.randint(0, 5000),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "favorite_bar": random.choice(self.BAR_NAMES),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Phone", "Instagram"]),
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Google", "TikTok", "Event"]),
            "groups_usually": random.randint(1, 8),
            "korean_style": random.choice([False, False, True]),
            "allergies": random.choice(["None", "None", "Nuts", "Dairy", "Gluten"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "Karaoke regular", "Birthday in December", "Loves Arabic ballads", "Sings duets", "VIP room regular", "Open mic performer"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Karaoke Session Booking")
    def generate_karaoke_session_booking(self, bar=None, room=None, customer=None, session_type=None, days_from_now=None, status=None):
        """Generates a karaoke session booking with room, time, guests, package, pricing, payment and status.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``session_type`` (default ``None``): Optional session type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``bar_id``, ``bar_name``, ``city``, ``room_id``, ``room_number``, ``room_type``, ``customer_id``, ``customer_name``, ``customer_phone``, ``session_type``, ``session_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_hours``, ``guests_count``, ``adults_count``, ``minors_count``, ``birthday_guest``, ``birthday_person_name``, ``birthday_cake``, ``decorations``, ``corporate_company``, ``song_language``, ``playlist_favorites``, ``microphones_requested``, ``record_session``, ``food_preorder``, ``food_preorder_items``, ``room_fee``, ``package_fee``, ``food_beverage_charge``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``cake_allowed``, ``outside_food_allowed``, ``checked_in``, ``checked_in_at``, ``host_staff``, ``satisfaction_rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Karaoke Session Booking |
        """
        bar = bar or self.generate_karaoke_bar()
        room = room or self.generate_karaoke_room(bar)
        customer = customer or self.generate_karaoke_customer(city=bar.get("city"))
        session_type = session_type or random.choice(self.SESSION_TYPES)
        if session_type not in self.SESSION_TYPES:
            session_type = "Private Room"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(16, 23)
        hours = random.choice([1, 1.5, 2, 2.5, 3, 4])
        guests = random.randint(int(room.get("min_guests", 1) or 1), min(30, int(room.get("capacity", 10) or 10) + 2))
        room_fee = round(float(room.get("hourly_rate", 120)) * hours, 2)
        package_fee = round(random.uniform(300, 2000), 2) if session_type in ("Birthday Party", "Corporate Event") else 0.0
        minimum_spend = float(room.get("minimum_spend", 0) or 0)
        f_and_b = round(max(minimum_spend, guests * random.uniform(20, 80)), 2)
        subtotal = round(room_fee + package_fee + f_and_b, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        return {
            "booking_id": f"kbk_{secrets.token_hex(5)}",
            "booking_reference": f"KB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "bar_id": bar.get("bar_id"),
            "bar_name": bar.get("name"),
            "city": bar.get("city"),
            "room_id": room.get("room_id"),
            "room_number": room.get("room_number"),
            "room_type": room.get("room_type"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "session_type": session_type,
            "session_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(hours=hours)),
            "duration_hours": hours,
            "guests_count": guests,
            "adults_count": max(1, guests - random.randint(0, 4)),
            "minors_count": random.randint(0, 2) if bar.get("family_friendly") else 0,
            "birthday_guest": session_type == "Birthday Party",
            "birthday_person_name": self._person() if session_type == "Birthday Party" else None,
            "birthday_cake": random.choice([False, True]) if session_type == "Birthday Party" else False,
            "decorations": random.choice(["None", "Balloons", "Confetti", "Neon sign", "Birthday banner", "Flowers"]) if session_type in ("Birthday Party", "Corporate Event") else "None",
            "corporate_company": random.choice([None, None, "Gulf Tech", "Saudi Retail Group", "City Bank"]) if session_type == "Corporate Event" else None,
            "song_language": random.choice(["Arabic", "English", "Mixed", "Hindi", "Korean"]),
            "playlist_favorites": random.sample(self.SONG_TITLES, k=random.randint(1, 4)),
            "microphones_requested": random.randint(1, int(room.get("microphones", 2) or 2)),
            "record_session": random.choice([False, False, True]),
            "food_preorder": random.choice([False, True]),
            "food_preorder_items": random.sample(self.DRINK_ITEMS, k=random.randint(0, 3)) if random.choice([False, True]) else [],
            "room_fee": room_fee,
            "package_fee": package_fee,
            "food_beverage_charge": f_and_b,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "SING10", "BIRTHDAY15", "STUDENT20"]),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Phone", "Website", "Walk-in", "App", "WhatsApp", "Instagram"]),
            "cake_allowed": random.choice([True, True, False]),
            "outside_food_allowed": random.choice([False, False, True]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 45))) if day <= date.today() and random.choice([False, True]) else None,
            "host_staff": self._person(),
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day <= date.today() else None,
            "status": status or random.choice(self.BOOKING_STATUSES),
            "notes": random.choice(["", "Birthday surprise", "First time singing", "VIP room requested", "Corporate group", "Cake delivery at 9 PM", "Prefers Arabic songs"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Karaoke Song Request")
    def generate_karaoke_song_request(self, booking=None, room=None, singer_name=None, song_title=None, status=None):
        """Generates a karaoke song request with order, song details, singer, votes, playback and status.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``room`` (default ``None``): Optional room/space name override.
        - ``singer_name`` (default ``None``): Optional singer name override; a realistic value is chosen when omitted.
        - ``song_title`` (default ``None``): Optional song title override; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``request_id``, ``request_number``, ``booking_id``, ``booking_reference``, ``bar_id``, ``bar_name``, ``city``, ``room_id``, ``room_number``, ``room_type``, ``song_title``, ``artist_name``, ``genre``, ``language``, ``duration_seconds``, ``singer_name``, ``singer_customer_id``, ``singer_type``, ``duet_partner``, ``request_queue_order``, ``requested_at``, ``started_at``, ``finished_at``, ``played``, ``playback_duration_seconds``, ``skipped``, ``skip_reason``, ``score``, ``audience_votes``, ``crowd_reaction``, ``encore_requested``, ``pitch_shift``, ``tempo_percent``, ``vocal_echo``, ``recorded``, ``recording_url``, ``request_source``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karaoke Song Request |
        """
        booking = booking or self.generate_karaoke_session_booking()
        room = room or {"room_id": f"krm_{secrets.token_hex(3)}", "room_code": f"R-{random.randint(1, 99):02d}", "room_number": booking.get("room_number"), "room_type": booking.get("room_type"), "bar_name": booking.get("bar_name"), "city": booking.get("city")}
        singer_name = singer_name or self._person()
        song_title = song_title or random.choice(self.SONG_TITLES)
        requested = self._now() - timedelta(minutes=random.randint(1, 120))
        played = random.choice([True, True, True, False])
        order = random.randint(1, 30)
        return {
            "request_id": f"ksr_{secrets.token_hex(5)}",
            "request_number": f"SR-{random.randint(100000, 999999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "bar_id": booking.get("bar_id"),
            "bar_name": booking.get("bar_name"),
            "city": booking.get("city"),
            "room_id": room.get("room_id"),
            "room_number": room.get("room_number"),
            "room_type": room.get("room_type"),
            "song_title": song_title,
            "artist_name": random.choice(["Rashed Al Majed", "Mohammed Abdu", "Taylor Swift", "Adele", "Ed Sheeran", "Fairuz", "Kadim Al Sahir", "The Weeknd", "BTS", "Arijit Singh"]),
            "genre": random.choice(self.SONG_GENRES),
            "language": random.choice(["Arabic", "English", "French", "Hindi", "Korean", "Turkish"]),
            "duration_seconds": random.choice([150, 180, 210, 240, 270, 300]),
            "singer_name": singer_name,
            "singer_customer_id": booking.get("customer_id"),
            "singer_type": random.choice(["Solo", "Duet", "Group", "Kids", "Staff Pick"]),
            "duet_partner": self._person() if random.choice([False, True]) else None,
            "request_queue_order": order,
            "requested_at": self._iso(requested),
            "started_at": self._iso(requested + timedelta(minutes=random.randint(1, 20))) if played else None,
            "finished_at": self._iso(requested + timedelta(minutes=random.randint(4, 26))) if played else None,
            "played": played,
            "playback_duration_seconds": random.randint(60, 240) if played else 0,
            "skipped": not played and random.choice([False, False, True]),
            "skip_reason": random.choice([None, None, "Singer changed mind", "Too many requests", "Wrong song key", "No lyrics"]),
            "score": random.choice([None, None, 55, 65, 72, 80, 85, 90, 95, 100]) if played else None,
            "audience_votes": random.randint(0, 30) if played else 0,
            "crowd_reaction": random.choice([None, "cheering", "clapping", "dancing", "quiet", "sing-along"]) if played else None,
            "encore_requested": random.choice([False, False, True]) if played else False,
            "pitch_shift": random.choice([-4, -3, -2, -1, 0, 0, 0, 1, 2, 3, 4]),
            "tempo_percent": random.choice([85, 90, 95, 100, 105, 110, 115]),
            "vocal_echo": random.choice([True, True, False]),
            "recorded": random.choice([False, False, True]),
            "recording_url": f"https://cdn.karaoke.example.sa/recordings/{secrets.token_hex(4)}.mp3" if random.choice([False, False, True]) else None,
            "request_source": random.choice(["Touchscreen", "Tablet", "Staff", "QR Code", "Voice Request"]),
            "currency": "SAR",
            "status": status or random.choice(["queued", "queued", "playing", "played", "played", "skipped", "rejected", "cancelled"]),
            "notes": random.choice(["", "Singer requested key change", "Duet with partner", "Dedicated to wife", "First time singing", "Audience loved it", "Needs lyrics screen"]),
        }

    @keyword("Generate Karaoke Drink Order")
    def generate_karaoke_drink_order(self, booking=None, waiter_name=None, items_count=None, status=None):
        """Generates a karaoke bar drink/food order with items, totals, service, payment and status.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``waiter_name`` (default ``None``): Optional waiter name override; a realistic value is chosen when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``booking_id``, ``booking_reference``, ``bar_name``, ``city``, ``room_number``, ``customer_name``, ``waiter_name``, ``items``, ``items_count``, ``subtotal``, ``service_charge``, ``vat``, ``total``, ``currency``, ``order_time``, ``served_time``, ``payment_method``, ``payment_status``, ``minimum_spend_toward_room``, ``counts_toward_minimum_spend``, ``split_bill``, ``comped``, ``comp_reason``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Karaoke Drink Order |
        """
        booking = booking or self.generate_karaoke_session_booking()
        items_count = int(items_count) if items_count is not None else random.randint(1, 6)
        items = []
        for _ in range(items_count):
            item = random.choice(self.DRINK_ITEMS)
            qty = random.randint(1, 3)
            price = round(random.uniform(12, 75), 2)
            items.append({"item": item, "quantity": qty, "unit_price": price, "line_total": round(qty * price, 2)})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        service_charge = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal + service_charge) * 0.15, 2)
        total = round(subtotal + service_charge + vat, 2)
        return {
            "order_id": f"kbord_{secrets.token_hex(5)}",
            "order_number": f"KBO-{random.randint(100000, 999999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "bar_name": booking.get("bar_name"),
            "city": booking.get("city"),
            "room_number": booking.get("room_number"),
            "customer_name": booking.get("customer_name"),
            "waiter_name": waiter_name or self._person(),
            "items": items,
            "items_count": sum(i["quantity"] for i in items),
            "subtotal": subtotal,
            "service_charge": service_charge,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "order_time": self._iso(self._now() - timedelta(minutes=random.randint(5, 120))),
            "served_time": self._iso(self._now() - timedelta(minutes=random.randint(1, 40))) if random.choice([False, True]) else None,
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Room Tab", "Table Tab"]),
            "payment_status": random.choice(["paid", "paid", "paid", "open_tab", "pending"]),
            "minimum_spend_toward_room": random.choice([True, True, False]),
            "counts_toward_minimum_spend": True,
            "split_bill": random.choice([False, False, False, True]),
            "comped": random.choice([False, False, False, True]),
            "comp_reason": random.choice([None, None, None, "Birthday", "VIP guest", "Late order", "Wrong item"]),
            "notes": random.choice(["", "No ice", "Extra straws", "Bring before song", "Less sugar", "Split with room 2"]),
            "status": status or random.choice(["placed", "preparing", "served", "served", "completed", "completed", "cancelled"]),
        }

    @keyword("Generate Karaoke Membership")
    def generate_karaoke_membership(self, bar=None, customer=None, tier=None, status=None):
        """Generates a karaoke bar membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``bar_id``, ``bar_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``room_discount_percent``, ``free_hours_included``, ``free_hours_used``, ``priority_booking``, ``free_microphone``, ``birthday_free_hour``, ``free_soft_drink``, ``free_popcorn``, ``discount_food_percent``, ``recording_discount_percent``, ``guest_passes``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Student``, ``Couple``, ``Family``, ``Super Star``.

        Example:
        | ${result}= | Generate Karaoke Membership |
        """
        bar = bar or self.generate_karaoke_bar()
        customer = customer or self.generate_karaoke_customer(city=bar.get("city"))
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 99, "Silver": 199, "Gold": 349, "VIP": 599, "Student": 79, "Couple": 299, "Family": 499, "Super Star": 999}
        price = round(float(price_map.get(tier, 199)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"kms_{secrets.token_hex(5)}",
            "membership_number": f"KM-{random.randint(100000, 999999)}",
            "bar_id": bar.get("bar_id"),
            "bar_name": bar.get("name"),
            "city": bar.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "room_discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 20, "Student": 10, "Couple": 10, "Family": 15, "Super Star": 25}.get(tier, 10),
            "free_hours_included": {"Basic": 1, "Silver": 2, "Gold": 4, "VIP": 8, "Student": 2, "Couple": 4, "Family": 6, "Super Star": 999}.get(tier, 2),
            "free_hours_used": random.randint(0, 4),
            "priority_booking": tier in ("Gold", "VIP", "Family", "Super Star"),
            "free_microphone": tier in ("VIP", "Super Star"),
            "birthday_free_hour": random.choice([True, True, False]),
            "free_soft_drink": random.choice([True, False]),
            "free_popcorn": random.choice([True, True, False]),
            "discount_food_percent": random.choice([0, 5, 10, 15]),
            "recording_discount_percent": random.choice([0, 10, 20]),
            "guest_passes": random.randint(0, 4),
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 1200), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Loves VIP rooms", "Birthday month", "Regular singer", "Family membership", "Student discount", "Super star singer"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Karaoke Bar Review")
    def generate_karaoke_bar_review(self, booking=None, bar=None, rating=None):
        """Generates a karaoke bar review with ratings, comment, recommendation, response and status.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``bar`` (default ``None``): Optional bar value; the default or a generated value is used when omitted.
        - ``rating`` (default ``None``): Optional review/test rating override.

        Returns:
        Dictionary with keys: ``review_id``, ``booking_id``, ``booking_reference``, ``bar_id``, ``bar_name``, ``city``, ``room_type``, ``reviewer_name``, ``rating``, ``sound_rating``, ``room_rating``, ``service_rating``, ``song_selection_rating``, ``value_rating``, ``comment``, ``would_recommend``, ``would_return``, ``visit_date``, ``group_size``, ``song_genres_sung``, ``photos_shared``, ``verified_booking``, ``helpful_count``, ``bar_response``, ``response_date``, ``created_at``, ``status``.

        Example:
        | ${result}= | Generate Karaoke Bar Review |
        """
        booking = booking or self.generate_karaoke_session_booking()
        bar = bar or {"bar_id": booking.get("bar_id"), "name": booking.get("bar_name"), "city": booking.get("city")}
        rating = int(rating) if rating is not None else random.choice([2, 3, 4, 4, 5, 5, 5, 5])
        comments = {
            1: ["Room was not cleaned and microphones were broken.", "Very disappointing service and sound quality."],
            2: ["Okay room but songs list kept freezing.", "Too loud and staff took long to bring drinks."],
            3: ["Fun night overall but the room felt small.", "Good sound but slow service on weekend."],
            4: ["Great night with friends! Room was clean and staff helpful.", "Awesome song selection and good sound.", "Birthday booking was well organized."],
            5: ["Best karaoke night in Riyadh! Highly recommend.", "Amazing VIP room and super friendly staff!", "Unforgettable birthday party - thank you!"],
        }
        return {
            "review_id": f"krv_{secrets.token_hex(4)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "bar_id": bar.get("bar_id"),
            "bar_name": bar.get("name"),
            "city": bar.get("city"),
            "room_type": booking.get("room_type"),
            "reviewer_name": self._person(),
            "rating": rating,
            "sound_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "room_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "service_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "song_selection_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "value_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "comment": random.choice(comments.get(rating, comments[4])),
            "would_recommend": rating >= 4,
            "would_return": rating >= 3,
            "visit_date": booking.get("session_date"),
            "group_size": booking.get("guests_count"),
            "song_genres_sung": random.sample(self.SONG_GENRES, k=random.randint(1, 3)),
            "photos_shared": random.randint(0, 5),
            "verified_booking": random.choice([True, True, False]),
            "helpful_count": random.randint(0, 200),
            "bar_response": random.choice([None, None, "Thank you for singing with us!", "We are glad you had fun!", "We are sorry to hear this - please contact us."]),
            "response_date": (date.today() - timedelta(days=random.randint(0, 5))).isoformat() if random.choice([False, True]) else None,
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 90))),
            "status": random.choice(["published", "published", "published", "pending_moderation", "hidden"]),
        }
