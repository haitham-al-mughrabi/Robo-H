import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ComedyClubDataGenerator:
    """
    Robot Framework library for comedy-club test data: clubs, comedians, shows,
    lineups, tables, ticket bookings, drink orders and reviews.

    Examples:
    | ${club}= | Generate Comedy Club | city=Riyadh |
    | ${comedian}= | Generate Comedian | style=Stand-Up |
    | ${show}= | Generate Comedy Show | club=${club} | host=${comedian} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    COMEDY_STYLES = ["Stand-Up", "Improv", "Sketch", "Roast", "Clean Comedy", "Observational", "Dark Comedy", "Physical Comedy", "Musical Comedy", "Storytelling", "Satire", "Family-Friendly", "Crowd Work", "Character Comedy"]
    SHOW_TYPES = ["Open Mic", "Headliner Show", "Late Night Show", "Improv Night", "Roast Battle", "Ladies Night", "Clean Comedy Night", "Competition", "New Material Night", "Improvised Musical", "Sketch Showcase", "Holiday Special"]
    LANGUAGE_OPTIONS = ["Arabic", "English", "Bilingual", "Gulf Arabic", "Egyptian Arabic"]
    AGE_RATINGS = ["All Ages", "13+", "16+", "18+", "21+"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "seated", "completed", "completed", "cancelled", "no_show"]
    SHOW_STATUSES = ["announced", "ticket_sales_open", "ticket_sales_open", "sold_out", "scheduled", "doors_open", "in_progress", "completed", "completed", "cancelled"]
    TABLE_TYPES = ["Front Row Table", "Standard Table", "VIP Booth", "Bar Seat", "High Top", "Balcony Seat", "Shared Table", "Standing Ticket"]
    DRINK_ITEMS = ["Soft Drink", "Water", "Fresh Juice", "Americano", "Cappuccino", "Mint Lemonade", "Popcorn", "Nachos", "Chicken Wings", "Mozzarella Sticks", "Fries", "Mocktail", "Karak Tea", "Hummus Platter", "Cheesecake"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["The Laugh Factory Riyadh", "Comedy Cellar KSA", "Smile Club", "Punchline House", "The Comedy Room", "Mic Drop Club", "Laugh Lounge", "Stand-up Nation"]
    STAGE_NAMES = ["Comedian X", "Abu Laith", "The Real Talk", "Laughing Nomad", "Funny Bones", "Saudi Stand-Up", "JokeSmith", "The Giggler", "Mr. Punchline", "Comedy Queen", "Desert Jokes", "Mr. Crowdwork"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ComedyClubDataGenerator.FIRST_NAMES)} {random.choice(ComedyClubDataGenerator.LAST_NAMES)}"

    @keyword("Get Comedy Club Event Types")
    def get_comedy_club_event_types(self):
        """Returns supported comedy-club show/event types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Comedy Club Event Types |
        """
        return list(self.SHOW_TYPES)

    @keyword("Get Comedy Styles")
    def get_comedy_styles(self):
        """Returns supported comedy styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Comedy Styles |
        """
        return list(self.COMEDY_STYLES)

    @keyword("Generate Comedy Club")
    def generate_comedy_club(self, name=None, city=None, status=None):
        """Generates a comedy club with capacity, stage, show schedule, food/drink, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``opened_year``, ``floor_area_sqm``, ``seating_capacity``, ``standing_capacity``, ``tables_count``, ``stage_size_m``, ``stage_backdrop``, ``sound_system``, ``lighting``, ``green_room``, ``bar``, ``kitchen``, ``two_drink_minimum``, ``food_available``, ``valet_parking``, ``parking_spaces``, ``wheelchair_accessible``, ``shows_per_week``, ``show_languages``, ``show_types``, ``average_ticket_price``, ``vip_ticket_price``, ``minimum_spend_sar``, ``drink_price_average``, ``currency``, ``age_policy``, ``ticket_partner``, ``live_streaming``, ``merch_sales``, ``open_mic_weekly``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Comedy Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        capacity = random.randint(60, 600)
        return {
            "club_id": f"cclub_{secrets.token_hex(4)}",
            "club_code": f"CC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@comedyclub.example.sa",
            "website": f"https://www.comedyclub_{secrets.token_hex(2)}.example.sa",
            "opened_year": random.randint(2012, 2024),
            "floor_area_sqm": round(random.uniform(150, 1200), 1),
            "seating_capacity": capacity,
            "standing_capacity": random.randint(0, 120),
            "tables_count": int(capacity / random.uniform(4, 8)),
            "stage_size_m": f"{random.randint(4, 12)}x{random.randint(3, 8)}",
            "stage_backdrop": random.choice(["Brick wall", "Curtain", "Neon logo", "LED screen", "Wood panels"]),
            "sound_system": random.choice(["JBL Professional", "Bose", "Yamaha", "Local sound system"]),
            "lighting": random.choice(["Stage spotlights", "RGB wash", "Follow spot + LED", "Warm stage lighting"]),
            "green_room": random.choice([True, True, False]),
            "bar": random.choice([True, True, True, False]),
            "kitchen": random.choice([True, False]),
            "two_drink_minimum": random.choice([True, True, False]),
            "food_available": random.choice([True, True, False]),
            "valet_parking": random.choice([True, False]),
            "parking_spaces": random.randint(0, 180),
            "wheelchair_accessible": random.choice([True, True, False]),
            "shows_per_week": random.randint(2, 14),
            "show_languages": random.sample(self.LANGUAGE_OPTIONS, k=random.randint(1, 3)),
            "show_types": random.sample(self.SHOW_TYPES, k=random.randint(3, 6)),
            "average_ticket_price": round(random.uniform(60, 320), 2),
            "vip_ticket_price": round(random.uniform(180, 600), 2),
            "minimum_spend_sar": round(random.uniform(0, 150), 2),
            "drink_price_average": round(random.uniform(18, 55), 2),
            "currency": "SAR",
            "age_policy": random.choice(self.AGE_RATINGS),
            "ticket_partner": random.choice(["Own Website", "PlatinumList", "Eventbrite", "Bookmyshow", "Social Media", "Box Office"]),
            "live_streaming": random.choice([False, False, True]),
            "merch_sales": random.choice([True, True, False]),
            "open_mic_weekly": random.choice([True, True, False]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 2500),
            "status": status or random.choice(["open", "open", "open", "open", "renovation", "closed"]),
            "notes": random.choice(["", "Bilingual shows", "Late-night weekends", "Home of open mic", "Great food menu", "Local comedy hub"]),
        }

    @keyword("Generate Comedian")
    def generate_comedian(self, club=None, stage_name=None, style=None, status=None):
        """Generates a comedian profile with style, language, credits, fees, ratings and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``stage_name`` (default ``None``): Optional stage name override; a realistic value is chosen when omitted.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``comedian_id``, ``comedian_code``, ``stage_name``, ``real_name``, ``gender``, ``age``, ``city``, ``home_club_id``, ``home_club_name``, ``phone``, ``email``, ``primary_style``, ``styles``, ``languages``, ``experience_years``, ``sets_per_month``, ``total_shows``, ``headliner``, ``mc_experience``, ``improv_skills``, ``clean_material``, ``min_age``, ``avg_set_minutes``, ``signature_joke``, ``awards``, ``tv_appearances``, ``podcast_appearances``, ``instagram_followers``, ``youtube_subscribers``, ``tiktok_followers``, ``booking_fee``, ``per_minute_rate``, ``currency``, ``travel_ready``, ``requires_clean_set``, ``rating``, ``reviews_count``, ``availability``, ``home_city_shows_this_month``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Comedian |
        """
        club = club or self.generate_comedy_club()
        stage_name = stage_name or random.choice(self.STAGE_NAMES)
        style = style or random.choice(self.COMEDY_STYLES)
        if style not in self.COMEDY_STYLES:
            style = "Stand-Up"
        return {
            "comedian_id": f"cmed_{secrets.token_hex(4)}",
            "comedian_code": f"COM-{random.randint(1000, 9999)}",
            "stage_name": stage_name,
            "real_name": self._person(),
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(18, 58),
            "city": random.choice(self.CITIES),
            "home_club_id": club.get("club_id"),
            "home_club_name": club.get("name"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"comedian_{secrets.token_hex(3)}@example.sa",
            "primary_style": style,
            "styles": list(dict.fromkeys([style] + random.sample(self.COMEDY_STYLES, k=random.randint(1, 3)))),
            "languages": random.sample(self.LANGUAGE_OPTIONS, k=random.randint(1, 2)),
            "experience_years": random.randint(1, 20),
            "sets_per_month": random.randint(1, 25),
            "total_shows": random.randint(5, 1500),
            "headliner": random.choice([True, True, False]),
            "mc_experience": random.choice([True, True, False]),
            "improv_skills": random.choice([False, False, True]),
            "clean_material": style in ("Clean Comedy", "Family-Friendly") or random.choice([False, True]),
            "min_age": random.choice([13, 16, 18, 21]),
            "avg_set_minutes": random.choice([5, 10, 15, 20, 30, 45, 60]),
            "signature_joke": random.choice(["Airport security in Saudi", "Family group chat", "Riyadh traffic", "Work from home", "Parents on WhatsApp", "Coffee addiction", "Gym excuses", "Online shopping"]),
            "awards": random.sample(["Best Newcomer", "Club Favorite", "Comedy Festival Winner", "Viral Clip Award", "Headliner of the Year", "None"], k=random.randint(0, 2)),
            "tv_appearances": random.randint(0, 5),
            "podcast_appearances": random.randint(0, 20),
            "instagram_followers": random.randint(100, 350000),
            "youtube_subscribers": random.randint(0, 200000),
            "tiktok_followers": random.randint(0, 500000),
            "booking_fee": round(random.uniform(1000, 25000), 2),
            "per_minute_rate": round(random.uniform(100, 800), 2),
            "currency": "SAR",
            "travel_ready": random.choice([True, True, False]),
            "requires_clean_set": random.choice([False, False, True]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(0, 600),
            "availability": random.choice(["available", "available", "busy", "touring", "on_leave", "inactive"]),
            "home_city_shows_this_month": random.randint(0, 12),
            "status": status or random.choice(["active", "active", "active", "headliner", "touring", "newcomer", "inactive"]),
            "notes": random.choice(["", "Great crowd work", "Bilingual sets", "Clean show host", "Viral clip creator", "Strong local following"]),
        }

    @keyword("Generate Comedy Show")
    def generate_comedy_show(self, club=None, host=None, show_type=None, days_from_now=None, status=None):
        """Generates a comedy show with date, lineup, host, ticket tiers, capacity, pricing and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``host`` (default ``None``): Optional host value; the default or a generated value is used when omitted.
        - ``show_type`` (default ``None``): Optional show type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``show_id``, ``show_code``, ``title``, ``club_id``, ``club_name``, ``city``, ``show_type``, ``show_date``, ``doors_open_time``, ``start_time``, ``end_time``, ``duration_minutes``, ``language``, ``age_rating``, ``host_id``, ``host_name``, ``lineup``, ``lineup_count``, ``headliner_name``, ``openers_count``, ``improv_group``, ``musical_act``, ``capacity``, ``tickets_sold``, ``tickets_available``, ``sellout``, ``attendance_rate_percent``, ``standard_price``, ``vip_price``, ``early_bird_price``, ``student_price``, ``group_price``, ``minimum_spend_sar``, ``currency``, ``two_drink_minimum``, ``ticket_tiers``, ``booking_platform``, ``livestream_tickets``, ``merch_available``, ``photos_allowed``, ``recorded``, ``media_rating``, ``audience_rating``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Comedy Show |
        """
        club = club or self.generate_comedy_club()
        host = host or self.generate_comedian(club)
        show_type = show_type or random.choice(club.get("show_types", self.SHOW_TYPES))
        if show_type not in self.SHOW_TYPES:
            show_type = "Headliner Show"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14, 30]))
        hour = random.choice([19, 20, 20, 21, 22])
        capacity = int(club.get("seating_capacity", 200)) + random.choice([0, 0, int(club.get("standing_capacity", 0) or 0)])
        sold = random.randint(0, capacity)
        price = round(random.uniform(60, 250), 2)
        return {
            "show_id": f"cshow_{secrets.token_hex(5)}",
            "show_code": f"SHOW-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "title": random.choice(["Friday Night Laughs", "Roast Night Live", "Open Mic Madness", "Bilingual Comedy Night", "Clean Comedy Special", "New Material Night", "All-Star Lineup", "Ladies Night Special", "Late Show", "Improv Night"]) + f" {day.year}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "show_type": show_type,
            "show_date": day.isoformat(),
            "doors_open_time": f"{hour - 1:02d}:{random.choice(['00', '30'])}",
            "start_time": f"{hour:02d}:{random.choice(['00', '15', '30'])}",
            "end_time": f"{hour + 2:02d}:{random.choice(['00', '15', '30'])}",
            "duration_minutes": random.choice([90, 105, 120, 135, 150]),
            "language": random.choice(club.get("show_languages", self.LANGUAGE_OPTIONS)),
            "age_rating": club.get("age_policy", random.choice(self.AGE_RATINGS)),
            "host_id": host.get("comedian_id"),
            "host_name": host.get("stage_name"),
            "lineup": [self.generate_comedian()["stage_name"] for _ in range(random.randint(2, 6))],
            "lineup_count": random.randint(3, 7),
            "headliner_name": random.choice(self.STAGE_NAMES),
            "openers_count": random.randint(1, 4),
            "improv_group": random.choice([None, None, "The Improvables", "Laugh Lab"]),
            "musical_act": random.choice([None, None, "Comedy Band", "Stand-Up Musician"]),
            "capacity": capacity,
            "tickets_sold": sold,
            "tickets_available": capacity - sold,
            "sellout": sold >= capacity,
            "attendance_rate_percent": round(sold * 100.0 / max(1, capacity), 1),
            "standard_price": price,
            "vip_price": round(float(club.get("vip_ticket_price", 350)), 2),
            "early_bird_price": round(price * 0.8, 2),
            "student_price": round(price * 0.7, 2),
            "group_price": round(price * 0.85, 2),
            "minimum_spend_sar": float(club.get("minimum_spend_sar", 0) or 0),
            "currency": "SAR",
            "two_drink_minimum": bool(club.get("two_drink_minimum", False)),
            "ticket_tiers": random.sample(["Early Bird", "Standard", "Premium", "VIP Booth", "Student", "Group", "Standing"], k=random.randint(2, 5)),
            "booking_platform": club.get("ticket_partner", random.choice(["Own Website", "PlatinumList", "Eventbrite", "Box Office"])),
            "livestream_tickets": random.randint(0, 200) if club.get("live_streaming") else 0,
            "merch_available": bool(club.get("merch_sales", False)),
            "photos_allowed": random.choice([False, False, True]),
            "recorded": random.choice([False, True]),
            "media_rating": round(random.uniform(3.5, 5.0), 1) if day < date.today() else None,
            "audience_rating": round(random.uniform(4.0, 5.0), 1) if day < date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(self.SHOW_STATUSES)),
            "notes": random.choice(["", "Sells out early", "Special guest appearance", "Spanish-style late show", "Corporate group booked", "VIP booth sold out", "Media attending"]),
        }

    @keyword("Generate Comedy Lineup Slot")
    def generate_comedy_lineup_slot(self, show=None, comedian=None, slot_order=None, status=None):
        """Generates a lineup slot with slot order, set length, payment, recording and status.

        Arguments:
        - ``show`` (default ``None``): Optional show value; the default or a generated value is used when omitted.
        - ``comedian`` (default ``None``): Optional comedian value; the default or a generated value is used when omitted.
        - ``slot_order`` (default ``None``): Optional slot order value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``slot_id``, ``slot_number``, ``show_id``, ``show_code``, ``show_title``, ``show_date``, ``club_name``, ``comedian_id``, ``comedian_stage_name``, ``comedian_languages``, ``slot_order``, ``slot_type``, ``set_length_minutes``, ``is_headliner``, ``is_host``, ``is_open_mic``, ``performance_start_time``, ``signature_segment``, ``clean_set``, ``fee``, ``currency``, ``travel_expenses``, ``hotel_required``, ``sound_check_time``, ``sound_check_done``, ``merch_sales_percent``, ``recorded_audio``, ``recorded_video``, ``performed``, ``audience_response``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Comedy Lineup Slot |
        """
        show = show or self.generate_comedy_show()
        comedian = comedian or self.generate_comedian()
        order = int(slot_order) if slot_order is not None else random.randint(1, int(show.get("lineup_count", 5)))
        slot_type = "Headliner" if order == int(show.get("lineup_count", 5)) else "Host" if order == 1 else random.choice(["Opener", "Feature", "Feature", "Guest", "Open Mic"])
        minutes = {"Headliner": random.choice([30, 40, 45, 60]), "Host": random.choice([10, 15]), "Feature": random.choice([15, 20, 25]), "Opener": random.choice([5, 8, 10]), "Guest": random.choice([10, 15]), "Open Mic": random.choice([3, 4, 5])}.get(slot_type, 10)
        fee = round(float(comedian.get("booking_fee", random.uniform(500, 5000))) * (1.0 if slot_type == "Headliner" else 0.25 if slot_type == "Feature" else 0.1 if slot_type in ("Opener", "Open Mic") else 0.05), 2)
        return {
            "slot_id": f"cslot_{secrets.token_hex(4)}",
            "slot_number": f"SLOT-{order:02d}",
            "show_id": show.get("show_id"),
            "show_code": show.get("show_code"),
            "show_title": show.get("title"),
            "show_date": show.get("show_date"),
            "club_name": show.get("club_name"),
            "comedian_id": comedian.get("comedian_id"),
            "comedian_stage_name": comedian.get("stage_name"),
            "comedian_languages": comedian.get("languages"),
            "slot_order": order,
            "slot_type": slot_type,
            "set_length_minutes": minutes,
            "is_headliner": slot_type == "Headliner",
            "is_host": slot_type == "Host",
            "is_open_mic": slot_type == "Open Mic",
            "performance_start_time": f"{int(str(show.get('start_time', '20:00')).split(':')[0]):02d}:{random.choice(['00', '15', '30'])}",
            "signature_segment": random.choice(["Crowd work", "Observational rant", "Story about family", "Impressions", "Roast battle", "Improv game", "Musical bit", "New material", "Clean set"]),
            "clean_set": bool(comedian.get("clean_material", False)),
            "fee": fee,
            "currency": "SAR",
            "travel_expenses": round(random.uniform(0, 1500), 2) if random.choice([False, False, True]) else 0.0,
            "hotel_required": random.choice([False, False, True]),
            "sound_check_time": random.choice(["17:00", "17:30", "18:00", "18:30"]),
            "sound_check_done": random.choice([True, True, False]),
            "merch_sales_percent": random.choice([0, 0, 20, 30]),
            "recorded_audio": random.choice([True, True, False]),
            "recorded_video": random.choice([True, False]),
            "performed": random.choice([False, True]) if date.fromisoformat(str(show.get("show_date", date.today().isoformat()))[:10]) < date.today() else False,
            "audience_response": random.choice([None, None, "great", "good", "average", "mixed"]),
            "notes": random.choice(["", "Strong opening", "Late arrival", "Bilingual set", "Crowd favorite", "First time at club"]),
            "status": status or random.choice(["invited", "confirmed", "confirmed", "confirmed", "arrived", "soundcheck_done", "performed", "cancelled", "no_show"]),
        }

    @keyword("Generate Comedy Club Table")
    def generate_comedy_club_table(self, club=None, table_type=None, status=None):
        """Generates a comedy club table with location, seats, minimum spend, reservation and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``table_type`` (default ``None``): Optional table type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``table_id``, ``table_number``, ``table_type``, ``club_id``, ``club_name``, ``city``, ``section``, ``row``, ``floor_level``, ``seats``, ``distance_from_stage_m``, ``stage_view``, ``booth``, ``high_top``, ``accessible``, ``minimum_spend_sar``, ``reservation_required``, ``reserved``, ``reserved_for``, ``reserved_show_id``, ``customer_id``, ``capacity_exceeded``, ``table_status``, ``last_cleaned_at``, ``service_charge_percent``, ``currency``, ``location_note``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Comedy Club Table |
        """
        club = club or self.generate_comedy_club()
        table_type = table_type or random.choice(self.TABLE_TYPES)
        if table_type not in self.TABLE_TYPES:
            table_type = "Standard Table"
        seats = 1 if table_type in ("Bar Seat", "Standing Ticket") else 8 if "VIP" in table_type else random.randint(2, 6)
        reserved = random.choice([True, True, False])
        return {
            "table_id": f"ctbl_{secrets.token_hex(4)}",
            "table_number": f"T-{random.randint(1, 60):02d}",
            "table_type": table_type,
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "section": random.choice(["Front Section", "Middle Section", "Back Section", "Balcony", "Bar Area", "VIP Area", "Side Stage"]),
            "row": random.choice(["A", "B", "C", "D", "E", "F"]),
            "floor_level": random.choice(["Main Floor", "Balcony", "Mezzanine"]),
            "seats": seats,
            "distance_from_stage_m": round(random.uniform(1, 25), 1),
            "stage_view": random.choice(["excellent", "excellent", "good", "partial", "restricted"]),
            "booth": "Booth" in table_type or "VIP" in table_type,
            "high_top": "High Top" in table_type,
            "accessible": random.choice([True, False]),
            "minimum_spend_sar": round(random.uniform(0, 300), 2),
            "reservation_required": random.choice([True, True, False]),
            "reserved": reserved,
            "reserved_for": self._person() if reserved else None,
            "reserved_show_id": f"cshow_{secrets.token_hex(3)}" if reserved else None,
            "customer_id": f"ccus_{secrets.token_hex(3)}" if reserved else None,
            "capacity_exceeded": False,
            "table_status": "reserved" if reserved else random.choice(["available", "available", "occupied", "cleaning", "out_of_service"]),
            "last_cleaned_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 120))),
            "service_charge_percent": random.choice([0, 0, 5, 10]),
            "currency": "SAR",
            "location_note": random.choice(["", "Close to stage", "Near bar", "Clear view", "Pillar may obstruct view", "Front row - interactive"]),
            "status": status or random.choice(["available", "reserved", "occupied", "cleaning", "out_of_service"]),
            "notes": random.choice(["", "VIP table", "Best view", "Bar stool", "Wheelchair accessible", "Front row - crowd work risk"]),
        }

    @keyword("Generate Comedy Ticket Booking")
    def generate_comedy_ticket_booking(self, show=None, table=None, customer_name=None, seats_count=None, status=None):
        """Generates a comedy ticket booking with seats, table, pricing, fees, VAT, payment and status.

        Arguments:
        - ``show`` (default ``None``): Optional show value; the default or a generated value is used when omitted.
        - ``table`` (default ``None``): Optional table value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``seats_count`` (default ``None``): Optional number of seats/tickets.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``show_id``, ``show_title``, ``show_date``, ``show_time``, ``club_name``, ``city``, ``customer_name``, ``customer_phone``, ``customer_email``, ``table_id``, ``table_number``, ``table_type``, ``seats_count``, ``ticket_tier``, ``unit_price``, ``subtotal``, ``service_fee``, ``discount``, ``promo_code``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``booking_date``, ``two_drink_minimum_acknowledged``, ``age_confirmed``, ``group_booking``, ``birthday_celebration``, ``meet_greet_package``, ``merch_preorder``, ``checked_in``, ``checked_in_time``, ``accessible_seating_requested``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Comedy Ticket Booking |
        """
        show = show or self.generate_comedy_show()
        table = table or self.generate_comedy_club_table()
        customer_name = customer_name or self._person()
        seats = int(seats_count) if seats_count is not None else random.randint(1, min(6, int(table.get("seats", 4))))
        unit_price = float(show.get("standard_price", 120))
        tier = random.choice(["Early Bird", "Standard", "Standard", "Premium", "VIP", "Student", "Group"])
        if tier == "VIP":
            unit_price = float(show.get("vip_price", unit_price * 2))
        elif tier == "Early Bird":
            unit_price = float(show.get("early_bird_price", unit_price * 0.8))
        elif tier == "Student":
            unit_price = float(show.get("student_price", unit_price * 0.7))
        subtotal = round(unit_price * seats, 2)
        service_fee = round(subtotal * random.uniform(0.05, 0.12), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal + service_fee - discount) * 0.15, 2)
        total = round(subtotal + service_fee - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        return {
            "booking_id": f"cbook_{secrets.token_hex(5)}",
            "booking_reference": f"CB-{str(show.get('show_date', date.today().isoformat()))[:10].replace('-', '')[2:]}-{random.randint(100, 999)}",
            "show_id": show.get("show_id"),
            "show_title": show.get("title"),
            "show_date": show.get("show_date"),
            "show_time": show.get("start_time"),
            "club_name": show.get("club_name"),
            "city": show.get("city"),
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "customer_email": f"booking_{secrets.token_hex(3)}@example.sa",
            "table_id": table.get("table_id"),
            "table_number": table.get("table_number"),
            "table_type": table.get("table_type"),
            "seats_count": seats,
            "ticket_tier": tier,
            "unit_price": unit_price,
            "subtotal": subtotal,
            "service_fee": service_fee,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "LAUGH10", "EARLY15", "STUDENT20"]),
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(total - paid, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Gift Card"]),
            "payment_status": "paid" if paid >= total else random.choice(["pending", "unpaid", "partial"]),
            "booking_channel": random.choice(["Website", "PlatinumList", "Eventbrite", "Phone", "Box Office", "Walk-in", "Hotel Concierge"]),
            "booking_date": (date.today() - timedelta(days=random.randint(0, 10))).isoformat(),
            "two_drink_minimum_acknowledged": random.choice([True, True, False]),
            "age_confirmed": random.choice([True, True, True, False]),
            "group_booking": seats >= 4,
            "birthday_celebration": random.choice([False, False, True]),
            "meet_greet_package": tier == "VIP" and random.choice([True, False]),
            "merch_preorder": random.choice([False, False, True]),
            "checked_in": random.choice([True, False]) if date.fromisoformat(str(show.get("show_date", date.today().isoformat()))[:10]) <= date.today() else False,
            "checked_in_time": self._iso(self._now() - timedelta(minutes=random.randint(10, 90))) if random.choice([False, True]) else None,
            "accessible_seating_requested": random.choice([False, False, True]),
            "notes": random.choice(["", "Front row requested", "Birthday mention", "No alcohol", "Group arrival 30 min before", "VIP table"]),
            "status": status or random.choice(self.BOOKING_STATUSES),
        }

    @keyword("Generate Comedy Drink Order")
    def generate_comedy_drink_order(self, booking=None, waiter_name=None, items_count=None, status=None):
        """Generates a comedy club drink/food order with items, minimum spend tracking, total, tip and status.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``waiter_name`` (default ``None``): Optional waiter name override; a realistic value is chosen when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``booking_id``, ``booking_reference``, ``show_title``, ``club_name``, ``customer_name``, ``table_number``, ``waiter_name``, ``items``, ``items_count``, ``subtotal``, ``service_charge``, ``tip``, ``vat``, ``total``, ``minimum_spend_sar``, ``minimum_spend_met``, ``amount_remaining_to_minimum``, ``currency``, ``order_time``, ``served_time``, ``payment_method``, ``payment_status``, ``food_items``, ``drink_items``, ``split_bill``, ``comped``, ``comp_reason``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Comedy Drink Order |
        """
        booking = booking or self.generate_comedy_ticket_booking()
        items_count = int(items_count) if items_count is not None else random.randint(1, 6)
        items = []
        for _ in range(items_count):
            item = random.choice(self.DRINK_ITEMS)
            qty = random.randint(1, 3)
            price = round(random.uniform(12, 65), 2)
            items.append({"item": item, "quantity": qty, "unit_price": price, "line_total": round(qty * price, 2)})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        service_charge = round(subtotal * 0.1, 2)
        tip = round(subtotal * random.choice([0.0, 0.0, 0.1, 0.15]), 2) if random.choice([False, True]) else 0.0
        vat = round((subtotal + service_charge) * 0.15, 2)
        total = round(subtotal + service_charge + vat + tip, 2)
        minimum_spend = float(booking.get("minimum_spend_sar", 0) or 0)
        return {
            "order_id": f"cdord_{secrets.token_hex(5)}",
            "order_number": f"CCO-{random.randint(100000, 999999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "show_title": booking.get("show_title"),
            "club_name": booking.get("club_name"),
            "customer_name": booking.get("customer_name"),
            "table_number": booking.get("table_number"),
            "waiter_name": waiter_name or self._person(),
            "items": items,
            "items_count": sum(i["quantity"] for i in items),
            "subtotal": subtotal,
            "service_charge": service_charge,
            "tip": tip,
            "vat": vat,
            "total": total,
            "minimum_spend_sar": minimum_spend,
            "minimum_spend_met": subtotal >= minimum_spend if minimum_spend else True,
            "amount_remaining_to_minimum": round(max(0.0, minimum_spend - subtotal), 2),
            "currency": "SAR",
            "order_time": self._iso(self._now() - timedelta(minutes=random.randint(5, 120))),
            "served_time": self._iso(self._now() - timedelta(minutes=random.randint(1, 40))) if random.choice([False, True]) else None,
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Room Tab", "Table Tab"]),
            "payment_status": random.choice(["paid", "paid", "paid", "open_tab", "pending"]),
            "food_items": [i["item"] for i in items if i["item"] in ("Popcorn", "Nachos", "Chicken Wings", "Mozzarella Sticks", "Fries", "Hummus Platter", "Cheesecake")],
            "drink_items": [i["item"] for i in items if i["item"] not in ("Popcorn", "Nachos", "Chicken Wings", "Mozzarella Sticks", "Fries", "Hummus Platter", "Cheesecake")],
            "split_bill": random.choice([False, False, False, True]),
            "comped": random.choice([False, False, False, True]),
            "comp_reason": random.choice([None, None, None, "VIP guest", "Birthday", "Late order", "Wrong item"]),
            "notes": random.choice(["", "No ice", "Extra napkins", "Two straws", "Spicy wings", "Serve before show starts"]),
            "status": status or random.choice(["placed", "preparing", "served", "served", "completed", "completed", "cancelled"]),
        }

    @keyword("Generate Comedy Club Review")
    def generate_comedy_club_review(self, show=None, club=None, comedian=None, rating=None):
        """Generates a comedy club review with ratings, comment, recommendation, response and status.

        Arguments:
        - ``show`` (default ``None``): Optional show value; the default or a generated value is used when omitted.
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``comedian`` (default ``None``): Optional comedian value; the default or a generated value is used when omitted.
        - ``rating`` (default ``None``): Optional review/test rating override.

        Returns:
        Dictionary with keys: ``review_id``, ``show_id``, ``show_title``, ``club_id``, ``club_name``, ``city``, ``comedian_id``, ``comedian_name``, ``reviewer_name``, ``rating``, ``comedy_rating``, ``venue_rating``, ``service_rating``, ``value_rating``, ``comment``, ``would_recommend``, ``would_return``, ``show_date``, ``group_size``, ``seat_quality``, ``photos_shared``, ``verified_ticket``, ``helpful_count``, ``club_response``, ``created_at``, ``status``.

        Example:
        | ${result}= | Generate Comedy Club Review |
        """
        show = show or self.generate_comedy_show()
        club = club or {"club_id": show.get("club_id"), "name": show.get("club_name"), "city": show.get("city")}
        comedian = comedian or {"comedian_id": f"cmed_{secrets.token_hex(3)}", "stage_name": show.get("headliner_name") or random.choice(self.STAGE_NAMES)}
        rating = int(rating) if rating is not None else random.choice([2, 3, 4, 4, 5, 5, 5])
        comments = {
            1: ["Show started very late and seats were cramped.", "Not funny and poor service."],
            2: ["Decent comics but slow drink service.", "Too crowded and the sound was poor."],
            3: ["Fun night but a couple of weak sets.", "Good experience but pricey drinks."],
            4: ["Really funny show and good atmosphere!", "Great lineup and friendly staff.", "Comedian was hilarious and crowd work was fun."],
            5: ["Best comedy night in town!", "Non-stop laughs all evening!", "Amazing host and headliner!"],
        }
        return {
            "review_id": f"crv_{secrets.token_hex(4)}",
            "show_id": show.get("show_id"),
            "show_title": show.get("title"),
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "comedian_id": comedian.get("comedian_id"),
            "comedian_name": comedian.get("stage_name"),
            "reviewer_name": self._person(),
            "rating": rating,
            "comedy_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "venue_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "service_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "value_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "comment": random.choice(comments.get(rating, comments[4])),
            "would_recommend": rating >= 4,
            "would_return": rating >= 3,
            "show_date": show.get("show_date"),
            "group_size": random.randint(1, 8),
            "seat_quality": random.choice(["front row", "great view", "good view", "side view", "restricted view"]),
            "photos_shared": random.randint(0, 5),
            "verified_ticket": random.choice([True, True, False]),
            "helpful_count": random.randint(0, 150),
            "club_response": random.choice([None, None, "Thank you for coming!", "We are glad you had fun!", "We are sorry to hear this - please contact us."]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 90))),
            "status": random.choice(["published", "published", "published", "pending_moderation", "hidden"]),
        }
