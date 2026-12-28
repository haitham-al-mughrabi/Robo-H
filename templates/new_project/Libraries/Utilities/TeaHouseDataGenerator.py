import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TeaHouseDataGenerator:
    """
    Robot Framework library for tea-house test data: tea houses, tea menu items,
    brewing sessions, tasting flights, bookings, orders, workshops and
    subscriptions.

    Examples:
    | ${teahouse}= | Generate Tea House | city=Riyadh |
    | ${tea}= | Generate Tea Menu Item | tea_house=${teahouse} | category=Green Tea |
    | ${booking}= | Generate Tea House Booking | tea_house=${teahouse} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TEA_TYPES = ["Green Tea", "Black Tea", "White Tea", "Oolong Tea", "Pu-erh Tea", "Herbal Tea", "Rooibos", "Matcha", "Masala Chai", "Mint Tea", "Sage Tea", "Hibiscus Tea", "Jasmine Tea", "Earl Grey", "Chamomile", "Ginger Tea", "Saffron Tea", "Karak Tea"]
    MENU_CATEGORIES = ["Hot Tea", "Iced Tea", "Milk Tea", "Matcha", "Herbal Infusions", "Desserts", "Pastries", "Sandwiches", "Breakfast", "Tea Sets", "Coffee", "Juices"]
    BREWING_METHODS = ["Western", "Gongfu", "Grandpa Style", "Cold Brew", "Teapot", "Pyramid Sachet", "Matcha Whisk", "Kettle Pour", "Samovar"]
    TEAWARE = ["Glass Teapot", "Ceramic Teapot", "Cast Iron Teapot", "Gaiwan", "French Press", "Matcha Bowl", "Glass Cup", "Porcelain Cup", "Thermos", "Clay Teapot"]
    SUBSCRIPTION_PLANS = ["Monthly Tea Box", "Premium Loose Leaf", "Matcha Club", "Herbal Wellness", "Tea & Snacks", "Collector's Box", "Weekly Office Box"]
    WORKSHOP_TYPES = ["Tea Tasting 101", "Matcha Ceremony", "Moroccan Mint Tea", "Tea & Chocolate Pairing", "Brewing Masterclass", "Herbal Tea Workshop", "Kids Tea Party", "Arabic Coffee & Tea"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "seated", "completed", "completed", "cancelled", "no_show"]
    ORDER_STATUSES = ["placed", "preparing", "ready", "served", "served", "completed", "cancelled", "refunded"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    HOUSE_NAMES = ["Chai Garden", "Al Noor Tea House", "The Tea Room", "Mint Leaf", "Saffron & Sage", "Tea Stories", "Oasis Tea Lounge", "Kettle & Leaf", "Cup of Calm"]
    TEA_NAMES = ["Moroccan Mint", "Karak Chai", "Jasmine Green", "Earl Grey", "Masala Chai", "Saffron Tea", "Hibiscus Cooler", "Matcha Latte", "Peach Iced Tea", "Chamomile Dream", "Sage & Lemon", "Royal Oolong", "White Peony", "Rooibos Vanilla", "Ginger Lemon", "Cardamom Tea", "Rose Black Tea", "Pu-erh Reserve"]
    ORIGINS = ["China", "India", "Morocco", "Sri Lanka", "Japan", "Kenya", "Turkey", "Taiwan", "Nepal", "Saudi Arabia"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(TeaHouseDataGenerator.FIRST_NAMES)} {random.choice(TeaHouseDataGenerator.LAST_NAMES)}"

    @keyword("Get Tea House Tea Types")
    def get_tea_house_tea_types(self):
        """Returns supported tea types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Tea House Tea Types |
        """
        return list(self.TEA_TYPES)

    @keyword("Get Tea House Menu Categories")
    def get_tea_house_menu_categories(self):
        """Returns supported tea-house menu categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Tea House Menu Categories |
        """
        return list(self.MENU_CATEGORIES)

    @keyword("Generate Tea House")
    def generate_tea_house(self, name=None, city=None, seats=None, status=None):
        """Generates a tea house with seating, menu, rooms, prices, events and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``seats`` (default ``None``): Optional seats value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tea_house_id``, ``tea_house_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``opened_year``, ``seats``, ``indoor_seats``, ``outdoor_seats``, ``private_rooms``, ``tea_types``, ``menu_items_count``, ``themes``, ``opening_hours``, ``wifi``, ``outdoor_seating``, ``family_section``, ``prayer_area``, ``board_games``, ``reading_corner``, ``tea_workshops``, ``retail_tea_shop``, ``delivery``, ``reservations``, ``average_tea_price``, ``high_tea_set_price``, ``currency``, ``staff_count``, ``tea_sommelier``, ``loyalty_program``, ``gift_cards``, ``rating``, ``reviews_count``, ``monthly_visitors``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tea House |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.HOUSE_NAMES)} {city}"
        seats = int(seats) if seats is not None else random.randint(20, 160)
        return {
            "tea_house_id": f"th_{secrets.token_hex(4)}",
            "tea_house_code": f"TH-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@teahouse.example.sa",
            "opened_year": random.randint(2012, 2024),
            "seats": seats,
            "indoor_seats": int(seats * random.uniform(0.5, 0.8)),
            "outdoor_seats": 0,
            "private_rooms": random.randint(0, 5),
            "tea_types": random.sample(self.TEA_TYPES, k=random.randint(5, 12)),
            "menu_items_count": random.randint(10, 60),
            "themes": random.sample(["Traditional", "Modern", "Garden", "Library", "Moroccan", "Japanese", "Arabic Majlis", "Minimalist"], k=random.randint(1, 3)),
            "opening_hours": random.choice(["07:00-23:00", "08:00-00:00", "09:00-23:00", "24/7", "15:00-01:00"]),
            "wifi": random.choice([True, True, False]),
            "outdoor_seating": random.choice([True, True, False]),
            "family_section": random.choice([True, True, False]),
            "prayer_area": random.choice([True, True, False]),
            "board_games": random.choice([True, False]),
            "reading_corner": random.choice([True, False]),
            "tea_workshops": random.choice([True, True, False]),
            "retail_tea_shop": random.choice([True, False]),
            "delivery": random.choice([True, True, False]),
            "reservations": random.choice([True, True, False]),
            "average_tea_price": round(random.uniform(12, 48), 2),
            "high_tea_set_price": round(random.uniform(95, 280), 2),
            "currency": "SAR",
            "staff_count": random.randint(3, 30),
            "tea_sommelier": random.choice([True, False]),
            "loyalty_program": random.choice([True, True, False]),
            "gift_cards": random.choice([True, False]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 3000),
            "monthly_visitors": random.randint(300, 12000),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "new_opening", "closed"]),
            "notes": random.choice(["", "Popular afternoon tea", "New matcha menu", "Hosts tea workshops", "Quiet reading corner", "Expanding outdoor terrace"]),
        }

    @keyword("Generate Tea Menu Item")
    def generate_tea_menu_item(self, tea_house=None, category=None, price=None, status=None):
        """Generates a tea-house menu item with type, origin, price, brewing guide, stock and status.

        Arguments:
        - ``tea_house`` (default ``None``): Optional tea house value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``menu_item_id``, ``sku``, ``item_name``, ``tea_house_id``, ``tea_house_name``, ``category``, ``tea_type``, ``origin``, ``description``, ``price``, ``cost``, ``margin_percent``, ``currency``, ``vat_percent``, ``serving_size``, ``brewing_method``, ``teaware``, ``water_temperature_c``, ``steep_seconds``, ``caffeine_level``, ``preparation_minutes``, ``calories``, ``allergens``, ``dietary_tags``, ``available``, ``stock_grams``, ``is_signature``, ``is_seasonal``, ``is_retail_pack``, ``image_url``, ``orders_count``, ``rating``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tea Menu Item |
        """
        tea_house = tea_house or self.generate_tea_house()
        category = category or random.choice(self.MENU_CATEGORIES)
        if category not in self.MENU_CATEGORIES:
            category = "Hot Tea"
        base = round(random.uniform(8, 90), 2)
        selling = round(float(price), 2) if price is not None else base
        is_tea = any(word in category for word in ("Tea", "Matcha", "Infusion"))
        return {
            "menu_item_id": f"thmi_{secrets.token_hex(4)}",
            "sku": f"THM-{random.randint(10000, 99999)}",
            "item_name": random.choice(self.TEA_NAMES) if is_tea else random.choice(["Cheese Cake", "Date Cake", "Croissant", "Maamoul", "Baklava", "Club Sandwich", "Avocado Toast", "Shakshuka", "Fruit Platter", "Pistachio Latte", "Orange Juice"]),
            "tea_house_id": tea_house.get("tea_house_id"),
            "tea_house_name": tea_house.get("name"),
            "category": category,
            "tea_type": random.choice(self.TEA_TYPES) if is_tea else None,
            "origin": random.choice(self.ORIGINS) if is_tea else random.choice(["Saudi Arabia", "Local Bakery", "Imported", "House-made"]),
            "description": random.choice(["Hand-picked leaves", "Traditional recipe", "House blend", "Organic loose leaf", "Freshly baked", "Served with dates", "Signature brew"]),
            "price": selling,
            "cost": round(selling * random.uniform(0.28, 0.5), 2),
            "margin_percent": round(random.uniform(45, 72), 1),
            "currency": "SAR",
            "vat_percent": 15,
            "serving_size": random.choice(["Cup", "Mug", "Glass", "Pot", "Bowl", "Slice", "Plate", "Set for 2"]),
            "brewing_method": random.choice(self.BREWING_METHODS) if is_tea else None,
            "teaware": random.choice(self.TEAWARE) if is_tea else None,
            "water_temperature_c": random.choice([70, 75, 80, 85, 90, 95, 100]) if is_tea else None,
            "steep_seconds": random.choice([60, 90, 120, 180, 240, 300, 600]) if is_tea else None,
            "caffeine_level": random.choice(["none", "low", "medium", "high"]) if is_tea else "none",
            "preparation_minutes": random.randint(2, 18),
            "calories": random.randint(0, 650),
            "allergens": random.sample(["Dairy", "Nuts", "Gluten", "Soy", "Eggs", "None"], k=random.randint(1, 3)),
            "dietary_tags": random.sample(["Vegan", "Vegetarian", "Gluten-Free", "Sugar-Free", "Organic", "Halal"], k=random.randint(0, 3)),
            "available": random.choice([True, True, True, False]),
            "stock_grams": random.randint(0, 5000) if is_tea else None,
            "is_signature": random.choice([False, False, True]),
            "is_seasonal": random.choice([False, False, False, True]),
            "is_retail_pack": random.choice([False, False, True]),
            "image_url": f"https://cdn.teahouse.example.sa/menu/{secrets.token_hex(3)}.jpg",
            "orders_count": random.randint(0, 7000),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "status": status or random.choice(["active", "active", "active", "active", "seasonal", "sold_out", "archived"]),
            "notes": random.choice(["", "Best seller", "Popular in winter", "Refreshing in summer", "New arrival", "Limited stock"]),
        }

    @keyword("Generate Tea Brewing Session")
    def generate_tea_brewing_session(self, menu_item=None, method=None, status=None):
        """Generates a tea brewing session with vessel, water, leaf ratio, steeps and tasting notes.

        Arguments:
        - ``menu_item`` (default ``None``): Optional menu item value; the default or a generated value is used when omitted.
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``brewing_id``, ``session_number``, ``menu_item_id``, ``tea_name``, ``tea_type``, ``origin``, ``tea_house_name``, ``brewed_at``, ``brewed_by``, ``method``, ``vessel``, ``vessel_volume_ml``, ``leaf_weight_g``, ``leaf_ratio_g_per_ml``, ``water_volume_ml``, ``water_temperature_c``, ``water_type``, ``rinse_tea``, ``preheat_vessel``, ``number_of_steeps``, ``steep_times_seconds``, ``total_steep_seconds``, ``liquor_color``, ``aroma``, ``tasting_notes``, ``bitterness``, ``sweetness``, ``astringency``, ``overall_score``, ``temperature_kept_c``, ``resteep_recommended``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Tea Brewing Session |
        """
        menu_item = menu_item or self.generate_tea_menu_item(category="Hot Tea")
        method = method or random.choice(self.BREWING_METHODS)
        if method not in self.BREWING_METHODS:
            method = "Western"
        steeps = random.randint(1, 4)
        return {
            "brewing_id": f"thbr_{secrets.token_hex(4)}",
            "session_number": f"BRW-{random.randint(100000, 999999)}",
            "menu_item_id": menu_item.get("menu_item_id"),
            "tea_name": menu_item.get("item_name"),
            "tea_type": menu_item.get("tea_type") or random.choice(self.TEA_TYPES),
            "origin": menu_item.get("origin"),
            "tea_house_name": menu_item.get("tea_house_name"),
            "brewed_at": self._iso(self._now() - timedelta(minutes=random.randint(0, 120))),
            "brewed_by": self._person(),
            "method": method,
            "vessel": random.choice(self.TEAWARE),
            "vessel_volume_ml": random.choice([120, 150, 200, 250, 300, 400, 500, 800, 1000]),
            "leaf_weight_g": round(random.uniform(2, 12), 1),
            "leaf_ratio_g_per_ml": round(random.uniform(0.01, 0.09), 3),
            "water_volume_ml": random.choice([150, 200, 250, 300, 400, 500, 800]),
            "water_temperature_c": random.choice([70, 75, 80, 85, 90, 95, 100]),
            "water_type": random.choice(["Filtered", "Spring Water", "Bottled Water", "Tap", "Purified"]),
            "rinse_tea": random.choice([True, False]),
            "preheat_vessel": random.choice([True, True, False]),
            "number_of_steeps": steeps,
            "steep_times_seconds": [random.choice([30, 45, 60, 90, 120, 180, 240]) for _ in range(steeps)],
            "total_steep_seconds": random.randint(60, 900),
            "liquor_color": random.choice(["pale yellow", "golden", "amber", "reddish", "dark brown", "green", "pink"]),
            "aroma": random.sample(["floral", "vegetal", "fruity", "smoky", "spicy", "earthy", "sweet", "herbal", "citrusy"], k=random.randint(1, 3)),
            "tasting_notes": random.sample(["sweet finish", "floral aftertaste", "light astringency", "creamy mouthfeel", "refreshing", "smooth", "bold", "honey notes", "minty"], k=random.randint(1, 3)),
            "bitterness": random.randint(1, 5),
            "sweetness": random.randint(1, 5),
            "astringency": random.randint(1, 5),
            "overall_score": round(random.uniform(6.5, 10.0), 1),
            "temperature_kept_c": round(random.uniform(70, 98), 1),
            "resteep_recommended": random.choice([True, True, False]),
            "notes": random.choice(["", "Excellent aroma", "Try lower temperature", "Good for gongfu", "Second steep best", "Too bitter if over-steeped"]),
            "status": status or random.choice(["completed", "completed", "completed", "in_progress", "test", "reviewed"]),
        }

    @keyword("Generate Tea Tasting Flight")
    def generate_tea_tasting_flight(self, tea_house=None, teas_count=None, status=None):
        """Generates a tea tasting flight with tea lineup, serving order, price, notes and status.

        Arguments:
        - ``tea_house`` (default ``None``): Optional tea house value; the default or a generated value is used when omitted.
        - ``teas_count`` (default ``None``): Optional number of teas items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``flight_id``, ``flight_code``, ``name``, ``tea_house_id``, ``tea_house_name``, ``description``, ``teas_count``, ``teas``, ``serving_order``, ``brewing_method``, ``includes_snacks``, ``snacks``, ``includes_palette_cleanser``, ``serving_time_minutes``, ``price``, ``vat``, ``total``, ``currency``, ``serves_people``, ``refillable_water``, ``tea_sommelier_led``, ``temperature_options``, ``requires_reservation``, ``available_days``, ``available_hours``, ``popularity_rating``, ``orders_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tea Tasting Flight |
        """
        tea_house = tea_house or self.generate_tea_house()
        count = int(teas_count) if teas_count is not None else random.randint(3, 6)
        lineup = []
        total_price = 0.0
        for index, tea_name in enumerate(random.sample(self.TEA_NAMES, k=min(count, len(self.TEA_NAMES))), start=1):
            price = round(random.uniform(10, 35), 2)
            total_price += price
            lineup.append({"order": index, "tea_name": tea_name, "tea_type": random.choice(self.TEA_TYPES), "origin": random.choice(self.ORIGINS), "serving_ml": random.choice([40, 50, 60, 75]), "aroma": random.choice(["floral", "fruity", "smoky", "herbal", "spicy", "sweet"]), "serving_price": price})
        flight_price = round(total_price * random.uniform(0.8, 1.0), 2)
        vat = round(flight_price * 0.15, 2)
        return {
            "flight_id": f"thfl_{secrets.token_hex(4)}",
            "flight_code": f"FLT-{random.randint(1000, 9999)}",
            "name": random.choice(["Around the World", "Single Origin Flight", "Tea House Favorites", "Green Tea Flight", "Herbal Flight", "Premium Reserve Flight", "Morning Flight", "Evening Flight"]),
            "tea_house_id": tea_house.get("tea_house_id"),
            "tea_house_name": tea_house.get("name"),
            "description": "A guided tasting of selected loose-leaf teas served in tasting cups.",
            "teas_count": len(lineup),
            "teas": lineup,
            "serving_order": "Light to bold",
            "brewing_method": random.choice(self.BREWING_METHODS),
            "includes_snacks": random.choice([True, True, False]),
            "snacks": random.sample(["Dates", "Biscuits", "Chocolate", "Pastries", "Dried fruit", "Nuts"], k=random.randint(0, 3)),
            "includes_palette_cleanser": random.choice([True, False]),
            "serving_time_minutes": random.choice([20, 30, 45, 60]),
            "price": flight_price,
            "vat": vat,
            "total": round(flight_price + vat, 2),
            "currency": "SAR",
            "serves_people": random.randint(1, 4),
            "refillable_water": True,
            "tea_sommelier_led": random.choice([True, False]),
            "temperature_options": random.choice(["hot only", "hot or iced", "iced only"]),
            "requires_reservation": random.choice([True, True, False]),
            "available_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 7)),
            "available_hours": random.choice(["10:00-22:00", "16:00-23:00", "08:00-12:00", "All day"]),
            "popularity_rating": round(random.uniform(3.8, 5.0), 1),
            "orders_count": random.randint(10, 2000),
            "status": status or random.choice(["active", "active", "active", "seasonal", "sold_out", "discontinued"]),
            "notes": random.choice(["", "Great for sharing", "Popular with tourists", "Limited daily spots", "Includes tasting card"]),
        }

    @keyword("Generate Tea House Booking")
    def generate_tea_house_booking(self, tea_house=None, guests_count=None, days_from_now=None, status=None):
        """Generates a table reservation with date, time, party size, seating, deposit and status.

        Arguments:
        - ``tea_house`` (default ``None``): Optional tea house value; the default or a generated value is used when omitted.
        - ``guests_count`` (default ``None``): Optional number of guests items; randomized when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``tea_house_id``, ``tea_house_name``, ``city``, ``lead_guest_name``, ``lead_guest_phone``, ``lead_guest_email``, ``booking_type``, ``booking_channel``, ``booking_date``, ``start_time``, ``duration_minutes``, ``guests_count``, ``children_count``, ``seating_preference``, ``table_number``, ``high_tea_set``, ``deposit_required``, ``deposit_paid``, ``currency``, ``occasion``, ``special_requests``, ``allergy_notes``, ``tea_preference``, ``deposit_refundable``, ``cancellation_hours``, ``reminder_sent``, ``checked_in``, ``check_in_at``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Tea House Booking |
        """
        tea_house = tea_house or self.generate_tea_house()
        guests = int(guests_count) if guests_count is not None else random.randint(1, 10)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22])
        lead = self._person()
        booking_type = random.choice(["Standard Table", "Window Table", "Outdoor Table", "Private Room", "High Tea Set", "Business Meeting", "Birthday", "Family Gathering"])
        deposit = round(guests * random.uniform(10, 40), 2) if guests >= 6 or "Private" in booking_type else 0.0
        return {
            "booking_id": f"thbk_{secrets.token_hex(5)}",
            "booking_reference": f"THB-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "tea_house_id": tea_house.get("tea_house_id"),
            "tea_house_name": tea_house.get("name"),
            "city": tea_house.get("city"),
            "lead_guest_name": lead,
            "lead_guest_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "lead_guest_email": f"guest_{secrets.token_hex(3)}@example.sa",
            "booking_type": booking_type,
            "booking_channel": random.choice(["Walk-in", "Phone", "Website", "WhatsApp", "Aggregator", "Hotel Concierge"]),
            "booking_date": day.isoformat(),
            "start_time": f"{hour:02d}:{random.choice(['00', '15', '30'])}",
            "duration_minutes": random.choice([60, 90, 120, 150, 180]),
            "guests_count": guests,
            "children_count": random.randint(0, 4),
            "seating_preference": random.choice(["Indoor", "Outdoor", "Window", "Corner", "Majlis", "Private Room", "Any"]),
            "table_number": f"T-{random.randint(1, 50)}",
            "high_tea_set": random.choice([True, False]),
            "deposit_required": deposit,
            "deposit_paid": deposit if random.choice([True, False]) else 0.0,
            "currency": "SAR",
            "occasion": random.choice(["None", "None", "Birthday", "Anniversary", "Business Meeting", "Family Reunion", "Proposal", "Graduation"]),
            "special_requests": random.sample(["Quiet table", "High chair", "Wheelchair access", "No smoking area", "Bring cake", "Tasting menu", "Decaf options"], k=random.randint(0, 2)),
            "allergy_notes": random.choice(["", "", "Nut allergy", "Lactose intolerant", "Gluten-free", "Caffeine-free"]),
            "tea_preference": random.choice(["Hot Tea", "Iced Tea", "Matcha", "Herbal", "No preference", "Tasting Flight"]),
            "deposit_refundable": random.choice([True, True, False]),
            "cancellation_hours": random.choice([2, 4, 24]),
            "reminder_sent": random.choice([True, False]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "check_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 60))) if day <= date.today() and random.choice([True, False]) else None,
            "status": status or random.choice(self.BOOKING_STATUSES),
            "notes": random.choice(["", "Regular guest", "Requested quiet corner", "Birthday cake to bring out at 7 PM", "Needs high chairs", "VIP table"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))),
        }

    @keyword("Generate Tea House Order")
    def generate_tea_house_order(self, tea_house=None, items_count=None, status=None):
        """Generates a tea-house order with items, tea options, extras, totals, VAT, tip and status.

        Arguments:
        - ``tea_house`` (default ``None``): Optional tea house value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``tea_house_id``, ``tea_house_name``, ``city``, ``order_type``, ``table_number``, ``customer_name``, ``customer_phone``, ``server_name``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``service_charge``, ``vat``, ``tip``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``loyalty_card``, ``promo_code``, ``ordered_at``, ``served_at``, ``order_duration_minutes``, ``gift_wrapped``, ``straw_requested``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Tea House Order |
        """
        tea_house = tea_house or self.generate_tea_house()
        count = int(items_count) if items_count is not None else random.randint(1, 6)
        items = []
        for _ in range(count):
            mi = self.generate_tea_menu_item(tea_house=tea_house)
            qty = random.randint(1, 3)
            items.append({"item_name": mi["item_name"], "category": mi["category"], "quantity": qty, "unit_price": float(mi["price"]), "line_total": round(qty * float(mi["price"]), 2), "milk": random.choice([True, False]) if "Tea" in mi["category"] or "Matcha" in mi["category"] else False, "sugar": random.choice(["none", "low", "normal", "extra"]) if "Tea" in mi["category"] or "Matcha" in mi["category"] else None, "temperature": random.choice(["hot", "iced"])})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        service_charge = round(subtotal * random.choice([0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount + service_charge) * 0.15, 2)
        tip = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]) if random.random() < 0.3 else 0.0, 2)
        total = round(subtotal - discount + service_charge + vat + tip, 2)
        opened = self._now() - timedelta(minutes=random.randint(5, 180))
        return {
            "order_id": f"thord_{secrets.token_hex(5)}",
            "order_number": f"THO-{opened.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "tea_house_id": tea_house.get("tea_house_id"),
            "tea_house_name": tea_house.get("name"),
            "city": tea_house.get("city"),
            "order_type": random.choice(["Dine-in", "Dine-in", "Takeaway", "Delivery", "Retail Bag"]),
            "table_number": f"T-{random.randint(1, 50)}" if random.choice([True, False]) else None,
            "customer_name": self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "server_name": self._person(),
            "items": items,
            "items_count": len(items),
            "subtotal": subtotal,
            "discount": discount,
            "service_charge": service_charge,
            "vat": vat,
            "tip": tip,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Gift Card", "Loyalty Points"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "open_tab"]),
            "loyalty_card": random.choice([None, None, "TH-1001", "TH-2045", "TH-8812"]),
            "promo_code": random.choice([None, None, None, "TEA10", "MINT5", "AFTERNOON15"]),
            "ordered_at": self._iso(opened),
            "served_at": self._iso(opened + timedelta(minutes=random.randint(3, 25))) if random.choice([True, False]) else None,
            "order_duration_minutes": random.randint(10, 120),
            "gift_wrapped": random.choice([False, False, True]) if random.random() < 0.2 else False,
            "straw_requested": random.choice([False, True]),
            "notes": random.choice(["", "No sugar", "Less milk", "Extra hot", "Takeaway cup", "Allergy: nuts"]),
            "status": status or random.choice(self.ORDER_STATUSES),
            "created_at": self._iso(opened),
        }

    @keyword("Generate Tea House Workshop")
    def generate_tea_house_workshop(self, tea_house=None, days_from_now=None, status=None):
        """Generates a tea workshop with type, schedule, instructor, capacity, price and status.

        Arguments:
        - ``tea_house`` (default ``None``): Optional tea house value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``workshop_id``, ``workshop_code``, ``title``, ``tea_house_id``, ``tea_house_name``, ``city``, ``host_name``, ``host_title``, ``workshop_date``, ``start_time``, ``duration_minutes``, ``capacity``, ``booked_count``, ``waitlist_count``, ``available_spots``, ``price_per_person``, ``currency``, ``deposit_required``, ``includes_materials``, ``includes_tasting``, ``includes_certificate``, ``includes_take_home_kit``, ``teas_included``, ``language``, ``audience``, ``level``, ``room``, ``registration_deadline_days``, ``refund_policy``, ``bookings``, ``reminder_sent``, ``photos_count``, ``rating``, ``status``, ``notes``, ``name``, ``phone``, ``seats``, ``paid``.

        Example:
        | ${result}= | Generate Tea House Workshop |
        """
        tea_house = tea_house or self.generate_tea_house()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 5, 7, 14, 21]))
        capacity = random.randint(6, 30)
        booked = random.randint(0, capacity)
        price = round(random.uniform(75, 420), 2)
        return {
            "workshop_id": f"thws_{secrets.token_hex(4)}",
            "workshop_code": f"WS-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "title": random.choice(self.WORKSHOP_TYPES),
            "tea_house_id": tea_house.get("tea_house_id"),
            "tea_house_name": tea_house.get("name"),
            "city": tea_house.get("city"),
            "host_name": self._person(),
            "host_title": random.choice(["Tea Sommelier", "Certified Tea Specialist", "Founder", "Tea Educator", "Guest Chef"]),
            "workshop_date": day.isoformat(),
            "start_time": random.choice(["10:00", "11:00", "12:00", "16:00", "17:00", "18:00", "19:00"]),
            "duration_minutes": random.choice([60, 90, 120, 150, 180]),
            "capacity": capacity,
            "booked_count": booked,
            "waitlist_count": random.randint(0, 10),
            "available_spots": capacity - booked,
            "price_per_person": price,
            "currency": "SAR",
            "deposit_required": random.choice([0.0, round(price * 0.3, 2), round(price * 0.5, 2)]),
            "includes_materials": random.choice([True, True, True, False]),
            "includes_tasting": random.choice([True, True, False]),
            "includes_certificate": random.choice([False, False, True]),
            "includes_take_home_kit": random.choice([False, False, True]),
            "teas_included": random.sample(self.TEA_TYPES, k=random.randint(3, 6)),
            "language": random.choice(["English", "Arabic", "Bilingual"]),
            "audience": random.choice(["Adults", "Adults", "Families", "Kids", "Beginners", "Professionals", "Solo-friendly"]),
            "level": random.choice(["Beginner", "All levels", "Intermediate", "Advanced"]),
            "room": random.choice(["Main Hall", "Workshop Room", "Private Room", "Garden Terrace", "Tea Bar"]),
            "registration_deadline_days": random.choice([1, 2, 3, 5, 7]),
            "refund_policy": random.choice(["Full refund 48h before", "50% refund 24h before", "Non-refundable", "Rebooking allowed"]),
            "bookings": [{"name": self._person(), "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}", "seats": random.randint(1, 3), "paid": random.choice([True, True, False])} for _ in range(min(3, max(0, booked)))],
            "reminder_sent": random.choice([True, False]),
            "photos_count": random.randint(0, 20),
            "rating": round(random.uniform(4.0, 5.0), 1) if day < date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["draft", "scheduled", "scheduled", "confirmed", "open", "full", "completed", "cancelled"])),
            "notes": random.choice(["", "Bring notebook", "Popular workshop", "Corporate group attending", "Kit includes tea samples", "Guest host from Japan"]),
        }

    @keyword("Generate Tea House Subscription")
    def generate_tea_house_subscription(self, tea_house=None, customer_name=None, plan=None, status=None):
        """Generates a tea subscription with plan, duration, pricing, delivery, preferences and status.

        Arguments:
        - ``tea_house`` (default ``None``): Optional tea house value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``tea_house_id``, ``tea_house_name``, ``customer_name``, ``customer_phone``, ``customer_email``, ``plan``, ``plan_description``, ``duration_months``, ``start_date``, ``next_delivery_date``, ``end_date``, ``monthly_price``, ``discount``, ``discounted_monthly_price``, ``total_contract_value``, ``currency``, ``delivery_included``, ``delivery_city``, ``delivery_address``, ``delivery_day_preference``, ``tea_preferences``, ``excluded_teas``, ``caffeine_preference``, ``tea_bags_or_loose``, ``includes_teaware``, ``includes_snacks``, ``auto_renew``, ``gift_subscription``, ``gift_message``, ``payment_method``, ``payment_status``, ``boxes_delivered``, ``boxes_remaining``, ``paused_until``, ``cancelled_date``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Tea House Subscription |
        """
        tea_house = tea_house or self.generate_tea_house()
        customer_name = customer_name or self._person()
        plan = plan or random.choice(self.SUBSCRIPTION_PLANS)
        if plan not in self.SUBSCRIPTION_PLANS:
            plan = "Monthly Tea Box"
        months = random.choice([1, 3, 6, 12])
        monthly_price = round(random.uniform(65, 420), 2)
        discount = round(monthly_price * random.choice([0.0, 0.05, 0.1, 0.15]), 2)
        per_month = round(monthly_price - discount, 2)
        total = round(per_month * months, 2)
        start = date.today() - timedelta(days=random.randint(0, 120))
        return {
            "subscription_id": f"thsub_{secrets.token_hex(5)}",
            "subscription_number": f"SUB-{start.year}-{random.randint(10000, 99999)}",
            "tea_house_id": tea_house.get("tea_house_id"),
            "tea_house_name": tea_house.get("name"),
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "customer_email": f"sub_{secrets.token_hex(3)}@example.sa",
            "plan": plan,
            "plan_description": f"{plan} - curated tea selection delivered every month.",
            "duration_months": months,
            "start_date": start.isoformat(),
            "next_delivery_date": (date.today() + timedelta(days=random.randint(1, 30))).isoformat(),
            "end_date": (start + timedelta(days=months * 30)).isoformat(),
            "monthly_price": monthly_price,
            "discount": discount,
            "discounted_monthly_price": per_month,
            "total_contract_value": total,
            "currency": "SAR",
            "delivery_included": random.choice([True, True, False]),
            "delivery_city": random.choice(self.CITIES),
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {random.choice(self.CITIES)}",
            "delivery_day_preference": random.choice(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Saturday"]),
            "tea_preferences": random.sample(self.TEA_TYPES, k=random.randint(2, 5)),
            "excluded_teas": random.sample(["Green Tea", "Black Tea", "Herbal Tea", "Matcha", "Chai", "Rooibos"], k=random.randint(0, 2)),
            "caffeine_preference": random.choice(["Regular", "Low Caffeine", "Decaf", "Mixed"]),
            "tea_bags_or_loose": random.choice(["Loose Leaf", "Loose Leaf", "Tea Bags", "Pyramid Bags"]),
            "includes_teaware": random.choice([False, False, True]),
            "includes_snacks": random.choice([False, True]),
            "auto_renew": random.choice([True, True, False]),
            "gift_subscription": random.choice([False, False, True]),
            "gift_message": random.choice([None, None, "Enjoy these lovely teas!", "Happy birthday!", "Best wishes"]) if random.random() < 0.2 else None,
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "boxes_delivered": random.randint(0, months),
            "boxes_remaining": random.randint(0, months),
            "paused_until": None,
            "cancelled_date": None,
            "status": status or random.choice(["active", "active", "active", "paused", "past_due", "cancelled", "expired", "completed"]),
            "notes": random.choice(["", "Prefers green teas", "Gift for mother", "Deliver to office", "No caffeine after 3 PM", "Loves trying new origins"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 90))),
        }
