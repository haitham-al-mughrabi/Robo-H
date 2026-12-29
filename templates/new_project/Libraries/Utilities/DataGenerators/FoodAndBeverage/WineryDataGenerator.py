import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class WineryDataGenerator:
    """
    Robot Framework library for winery test data: wineries, wines, visitors,
    tasting bookings, tour bookings, wine club memberships, orders and invoices.

    Examples:
    | ${winery}= | Generate Winery | city=Riyadh |
    | ${wine}= | Generate Winery Wine | winery=${winery} |
    | ${booking}= | Generate Wine Tasting Booking | winery=${winery} | visitor=${visitor} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    WINE_TYPES = ["Red Wine", "White Wine", "Rosé", "Sparkling", "Dessert Wine", "Fortified Wine", "Orange Wine", "Non-Alcoholic", "Reserve Red", "Reserve White", "Premium Red Blend", "Premium White Blend"]
    GRAPE_VARIETIES = ["Cabernet Sauvignon", "Merlot", "Syrah", "Pinot Noir", "Chardonnay", "Sauvignon Blanc", "Riesling", "Muscat", "Tempranillo", "Sangiovese", "Malbec", "Viognier", "Chenin Blanc", "Grenache"]
    WINE_COLORS = ["Ruby", "Garnet", "Deep Red", "Golden", "Straw", "Pale Yellow", "Pink", "Salmon", "Amber"]
    VISITOR_TYPES = ["Individual", "Couple", "Group", "Tourist", "VIP", "Wine Club Member", "Corporate Group", "Sommelier"]
    TOUR_TYPES = ["Classic Tour", "Premium Tour", "Private Tour", "Vineyard Walk", "Cellar Tour", "Sunset Tour", "Harvest Tour", "Sommelier Masterclass"]
    MEMBERSHIP_TIERS = ["Taster", "Enthusiast", "Connoisseur", "Collector", "Cellar Master", "Corporate", "VIP"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "AlUla", "Tabuk", "Makkah", "Madinah", "Khobar"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    WINERY_NAMES = ["Sahara Vineyards", "AlUla Wine Estate", "Desert Rose Winery", "Oasis Cellars", "Golden Dunes Winery", "Mountain View Estate", "Cedar Valley Winery", "Crimson Vineyards"]
    WINE_NAMES = ["Desert Ruby", "Golden Oasis", "AlUla Reserve", "Sahara Sunset", "Black Dune", "White Mirage", "Crimson Moon", "Royal Cellar", "Cedar Blend", "Coral Rose", "Silver Leaf", "Harvest Gold"]
    TASTING_NOTES = ["hints of blackberry and oak", "citrus and white blossom", "spiced cherry with cedar", "ripe peach and honey", "smoky cedar and dark chocolate", "crisp apple and mineral finish", "tropical fruit and vanilla", "dried fig and warm spice"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(WineryDataGenerator.FIRST_NAMES)} {random.choice(WineryDataGenerator.LAST_NAMES)}"

    @keyword("Get Winery Wine Types")
    def get_winery_wine_types(self):
        """Returns supported winery wine types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Winery Wine Types |
        """
        return list(self.WINE_TYPES)

    @keyword("Get Winery Grape Varieties")
    def get_winery_grape_varieties(self):
        """Returns supported wine grape varieties.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Winery Grape Varieties |
        """
        return list(self.GRAPE_VARIETIES)

    @keyword("Generate Winery")
    def generate_winery(self, name=None, city=None, status=None):
        """Generates a winery estate with vineyard, wines, facilities, tours, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``winery_id``, ``winery_code``, ``name``, ``owner_name``, ``winemaker``, ``tasting_room_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``opened_year``, ``estate_area_hectares``, ``vineyard_area_hectares``, ``vine_stock_count``, ``grape_varieties``, ``wine_types``, ``wines_count``, ``wine_cellar_storage``, ``tasting_room``, ``restaurant``, ``cafe``, ``hotel``, ``swimming_pool``, ``spa``, ``private_tasting_rooms``, ``terrace``, ``gift_shop``, ``wine_club``, ``wine_club_members``, ``vineyard_tours_daily``, ``tasting_types``, ``classic_tasting_price``, ``premium_tasting_price``, ``reserve_tasting_price``, ``tour_price``, ``private_tour_price``, ``food_pairing_price``, ``wine_club_monthly_price``, ``currency``, ``harvest_season``, ``annual_bottles_produced``, ``organic_certified``, ``sustainable_practices``, ``hand_harvest``, ``awards_count``, ``rating``, ``reviews_count``, ``tour_languages``, ``online_booking``, ``walk_ins_welcome``, ``parking_spaces``, ``wheelchair_accessible``, ``staff_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Winery |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.WINERY_NAMES)} {city}"
        return {
            "winery_id": f"winr_{secrets.token_hex(4)}",
            "winery_code": f"WY-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "winemaker": self._person(),
            "tasting_room_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@winery.example.sa",
            "website": f"https://www.winery_{secrets.token_hex(2)}.example.sa",
            "opened_year": random.randint(2000, 2023),
            "estate_area_hectares": round(random.uniform(5, 250), 1),
            "vineyard_area_hectares": round(random.uniform(2, 180), 1),
            "vine_stock_count": random.randint(5000, 400000),
            "grape_varieties": random.sample(self.GRAPE_VARIETIES, k=random.randint(3, 8)),
            "wine_types": random.sample(self.WINE_TYPES, k=random.randint(4, 8)),
            "wines_count": random.randint(3, 40),
            "wine_cellar_storage": random.choice(["Oak barrels", "Stainless steel tanks", "Concrete eggs", "Amphora", "Mixed"]),
            "tasting_room": random.choice([True, True, False]),
            "restaurant": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "hotel": random.choice([False, False, True]),
            "swimming_pool": random.choice([False, False, True]),
            "spa": random.choice([False, False, True]),
            "private_tasting_rooms": random.randint(0, 5),
            "terrace": random.choice([True, True, False]),
            "gift_shop": random.choice([True, True, False]),
            "wine_club": random.choice([True, True, False]),
            "wine_club_members": random.randint(0, 2500),
            "vineyard_tours_daily": random.choice([0, 1, 2, 3, 4]),
            "tasting_types": random.sample(["Classic Tasting", "Premium Tasting", "Reserve Tasting", "Vertical Tasting", "Food & Wine Pairing", "Sunset Tasting", "Private Sommelier Tasting", "Blind Tasting"], k=random.randint(3, 6)),
            "classic_tasting_price": round(random.uniform(80, 180), 2),
            "premium_tasting_price": round(random.uniform(150, 320), 2),
            "reserve_tasting_price": round(random.uniform(300, 650), 2),
            "tour_price": round(random.uniform(60, 150), 2),
            "private_tour_price": round(random.uniform(300, 900), 2),
            "food_pairing_price": round(random.uniform(250, 700), 2),
            "wine_club_monthly_price": round(random.uniform(150, 600), 2),
            "currency": "SAR",
            "harvest_season": random.choice(["August-October", "September-November", "July-September", "Year-round"]),
            "annual_bottles_produced": random.randint(5000, 800000),
            "organic_certified": random.choice([False, False, True]),
            "sustainable_practices": random.choice([True, True, False]),
            "hand_harvest": random.choice([True, True, False]),
            "awards_count": random.randint(0, 80),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "reviews_count": random.randint(10, 2500),
            "tour_languages": random.sample(["Arabic", "English", "French", "Spanish"], k=random.randint(1, 3)),
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "parking_spaces": random.randint(10, 200),
            "wheelchair_accessible": random.choice([True, True, False]),
            "staff_count": random.randint(8, 80),
            "opening_hours": random.choice(["09:00-20:00", "10:00-22:00", "09:00-18:00", "10:00-23:00", "11:00-21:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "harvest", "renovation", "closed"]),
            "notes": random.choice(["", "Award-winning reserve reds", "Beautiful sunset views", "Great food pairing", "Private tastings available", "Wine club popular", "Boutique estate"]),
        }

    @keyword("Generate Winery Wine")
    def generate_winery_wine(self, winery=None, wine_type=None, status=None):
        """Generates a winery wine with vintage, grapes, tasting notes, stock, price, awards and status.

        Arguments:
        - ``winery`` (default ``None``): Optional winery value; the default or a generated value is used when omitted.
        - ``wine_type`` (default ``None``): Optional wine type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``wine_id``, ``sku``, ``name``, ``wine_type``, ``vintage``, ``winery_id``, ``winery_name``, ``city``, ``grape_varieties``, ``blend_percentages``, ``alcohol_percent``, ``volume_ml``, ``sugar_g_per_l``, ``acidity_ph``, ``tannin_level``, ``color``, ``aroma``, ``tasting_notes``, ``food_pairing``, ``serving_temperature_c``, ``aging_potential_years``, ``fermentation``, ``barrel_aging_months``, ``bottle_size``, ``cork_type``, ``bottle_condition``, ``awards``, ``rating``, ``reviews_count``, ``limited_edition``, ``production_bottles``, ``stock_quantity``, ``reserved_quantity``, ``reorder_level``, ``bottle_price``, ``case_price``, ``currency``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Winery Wine |
        """
        winery = winery or self.generate_winery()
        wine_type = wine_type or random.choice(winery.get("wine_types", self.WINE_TYPES))
        if wine_type not in self.WINE_TYPES:
            wine_type = "Red Wine"
        vintage = random.randint(2015, 2025)
        grapes = random.sample(winery.get("grape_varieties", self.GRAPE_VARIETIES), k=min(len(winery.get("grape_varieties", self.GRAPE_VARIETIES)), random.randint(1, 3)))
        stock = random.randint(0, 500)
        bottle_price = round(random.uniform(60, 1500), 2)
        return {
            "wine_id": f"winw_{secrets.token_hex(4)}",
            "sku": f"WINE-{random.randint(10000, 99999)}",
            "name": random.choice(self.WINE_NAMES),
            "wine_type": wine_type,
            "vintage": vintage,
            "winery_id": winery.get("winery_id"),
            "winery_name": winery.get("name"),
            "city": winery.get("city"),
            "grape_varieties": grapes,
            "blend_percentages": {grape: random.randint(10, 100) for grape in grapes},
            "alcohol_percent": round(random.uniform(11.5, 15.5), 1) if "Non-Alcoholic" not in wine_type else 0.0,
            "volume_ml": random.choice([187, 375, 750, 750, 1500, 3000]),
            "sugar_g_per_l": round(random.uniform(0, 120), 1) if "Dessert" in wine_type or "Fortified" in wine_type else round(random.uniform(0, 8), 1),
            "acidity_ph": round(random.uniform(3.0, 3.8), 2),
            "tannin_level": random.choice(["Low", "Medium", "Medium", "High", "Very High"]),
            "color": random.choice(self.WINE_COLORS),
            "aroma": random.choice(["Blackberry", "Cherry", "Vanilla", "Oak", "Citrus", "Peach", "White flowers", "Spice", "Leather", "Honey", "Minerality"]),
            "tasting_notes": random.choice(self.TASTING_NOTES),
            "food_pairing": random.sample(["Grilled lamb", "Beef steak", "Roast chicken", "Seafood", "Pasta", "Cheese board", "Spicy dishes", "Desserts", "Salads"], k=random.randint(1, 3)),
            "serving_temperature_c": random.choice([6, 8, 10, 12, 14, 16, 18]),
            "aging_potential_years": random.randint(1, 25),
            "fermentation": random.choice(["Stainless steel", "Oak barrel", "Concrete egg", "Amphora", "Mixed"]),
            "barrel_aging_months": random.randint(0, 36),
            "bottle_size": "Standard 750ml" if random.choice([False, True]) else "Large format",
            "cork_type": random.choice(["Natural cork", "Synthetic", "Screw cap", "Crown cap"]),
            "bottle_condition": random.choice(["excellent", "excellent", "good", "good", "faulty"]) if random.choice([False, True]) else "excellent",
            "awards": random.sample(["Gold Medal", "Silver Medal", "Bronze Medal", "Critics Choice", "Best in Class", "90+ Points"], k=random.randint(0, 3)),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "reviews_count": random.randint(0, 800),
            "limited_edition": random.choice([False, False, True]),
            "production_bottles": random.randint(100, 50000),
            "stock_quantity": stock,
            "reserved_quantity": random.randint(0, stock),
            "reorder_level": random.randint(5, 30),
            "bottle_price": bottle_price,
            "case_price": round(bottle_price * 6 * 0.9, 2),
            "currency": "SAR",
            "notes": random.choice(["", "Cellar favorite", "Award winner", "Limited release", "Great with lamb", "Best served slightly chilled", "Popular wine club selection"]),
            "status": status or random.choice(["in_stock", "in_stock", "in_stock", "in_stock", "low_stock", "out_of_stock", "limited", "discontinued"]),
        }

    @keyword("Generate Winery Visitor")
    def generate_winery_visitor(self, name=None, city=None, status=None):
        """Generates a winery visitor with preferences, group details, history, membership and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_number``, ``name``, ``gender``, ``age``, ``phone``, ``email``, ``city``, ``district``, ``nationality``, ``visitor_type``, ``wine_experience``, ``wine_preference``, ``favorite_grape``, ``preferred_tasting``, ``food_allergies``, ``dietary_restrictions``, ``preferred_language``, ``group_size``, ``group_type``, ``arriving_by``, ``needs_parking``, ``prefers_terrace``, ``prefers_private_tasting``, ``wants_tour``, ``interested_in_wine_club``, ``has_membership``, ``membership_tier``, ``visits_count``, ``last_visit_date``, ``total_spend``, ``favorite_wine``, ``preferred_contact``, ``newsletter_subscribed``, ``birthday``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Winery Visitor |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        return {
            "visitor_id": f"winv_{secrets.token_hex(4)}",
            "visitor_number": f"WV-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": random.randint(21, 75),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"visitor_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "nationality": random.choice(["Saudi", "Saudi", "Saudi", "Egyptian", "Jordanian", "Lebanese", "French", "British", "American"]),
            "visitor_type": random.choice(self.VISITOR_TYPES),
            "wine_experience": random.choice(["Novice", "Beginner", "Intermediate", "Enthusiast", "Expert", "Sommelier"]),
            "wine_preference": random.choice(self.WINE_TYPES),
            "favorite_grape": random.choice(self.GRAPE_VARIETIES),
            "preferred_tasting": random.choice(["Classic Tasting", "Premium Tasting", "Reserve Tasting", "Food & Wine Pairing", "Private Tasting"]),
            "food_allergies": random.sample(["None", "None", "Nuts", "Dairy", "Gluten", "Shellfish", "Vegan", "Vegetarian"], k=random.randint(1, 2)),
            "dietary_restrictions": random.sample(["None", "None", "Vegetarian", "Vegan", "Gluten-free", "Halal", "Low sugar"], k=random.randint(1, 2)),
            "preferred_language": random.choice(["Arabic", "English", "French"]),
            "group_size": random.randint(1, 10),
            "group_type": random.choice(["Solo", "Couple", "Friends", "Family", "Corporate", "Tour Group"]),
            "arriving_by": random.choice(["Car", "Tour bus", "Taxi", "Ride share", "Hotel shuttle"]),
            "needs_parking": random.choice([True, True, False]),
            "prefers_terrace": random.choice([False, False, True]),
            "prefers_private_tasting": random.choice([False, False, True]),
            "wants_tour": random.choice([True, True, False]),
            "interested_in_wine_club": random.choice([False, False, True]),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "visits_count": random.randint(0, 20),
            "last_visit_date": (date.today() - timedelta(days=random.randint(1, 180))).isoformat() if random.choice([False, True]) else None,
            "total_spend": round(random.uniform(0, 8000), 2),
            "favorite_wine": random.choice(self.WINE_NAMES),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "newsletter_subscribed": random.choice([True, True, False]),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "referral_source": random.choice(["Walk-in", "Friend", "Website", "Instagram", "Hotel", "Wine club", "Tour operator"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "new", "vip", "inactive"]),
            "notes": random.choice(["", "Loves red wine", "Sommelier enthusiast", "VIP guest", "Wine club member", "Tour group leader", "Prefers whites", "Food pairing fan"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
        }

    @keyword("Generate Wine Tasting Booking")
    def generate_wine_tasting_booking(self, winery=None, visitor=None, days_from_now=None, status=None):
        """Generates a wine tasting booking with tasting type, wines, guests, schedule, pricing and status.

        Arguments:
        - ``winery`` (default ``None``): Optional winery value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``winery_id``, ``winery_name``, ``city``, ``visitor_id``, ``visitor_name``, ``visitor_phone``, ``tasting_type``, ``booking_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``guests_count``, ``wines_count``, ``wines``, ``wine_types``, ``food_pairing_included``, ``pairing_courses``, ``private_room``, ``terrace_seating``, ``guide_name``, ``guide_role``, ``dietary_restrictions``, ``allergy_notes``, ``designated_driver``, ``min_age_verified``, ``price_per_guest``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_paid``, ``booking_channel``, ``birthday_celebration``, ``checked_in``, ``satisfaction_rating``, ``wine_purchased_after``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Wine Tasting Booking |
        """
        winery = winery or self.generate_winery()
        visitor = visitor or self.generate_winery_visitor(city=winery.get("city"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(11, 20)
        tasting_type = random.choice(["Classic Tasting", "Premium Tasting", "Reserve Tasting", "Vertical Tasting", "Food & Wine Pairing", "Sunset Tasting", "Private Sommelier Tasting", "Blind Tasting"])
        guests = random.randint(1, 8)
        price_map = {"Classic Tasting": float(winery.get("classic_tasting_price", 120)), "Premium Tasting": float(winery.get("premium_tasting_price", 220)), "Reserve Tasting": float(winery.get("reserve_tasting_price", 420)), "Vertical Tasting": float(winery.get("reserve_tasting_price", 420)), "Food & Wine Pairing": float(winery.get("food_pairing_price", 400)), "Sunset Tasting": float(winery.get("premium_tasting_price", 220)), "Private Sommelier Tasting": float(winery.get("private_tour_price", 500)), "Blind Tasting": float(winery.get("premium_tasting_price", 220))}
        unit = round(price_map.get(tasting_type, 150), 2)
        subtotal = round(unit * guests, 2) if "Private" not in tasting_type else round(unit + max(0, guests - 2) * 80, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"wtbk_{secrets.token_hex(5)}",
            "booking_reference": f"WTB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "winery_id": winery.get("winery_id"),
            "winery_name": winery.get("name"),
            "city": winery.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "visitor_phone": visitor.get("phone"),
            "tasting_type": tasting_type,
            "booking_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=random.choice([60, 75, 90, 120]))),
            "duration_minutes": random.choice([60, 75, 90, 120]),
            "guests_count": guests,
            "wines_count": random.randint(3, 8),
            "wines": random.sample(self.WINE_NAMES, k=random.randint(3, 6)),
            "wine_types": random.sample(self.WINE_TYPES, k=random.randint(2, 4)),
            "food_pairing_included": "Food" in tasting_type or "Pairing" in tasting_type or random.choice([False, True]),
            "pairing_courses": random.randint(2, 5) if random.choice([False, True]) else 0,
            "private_room": "Private" in tasting_type or random.choice([False, False, True]),
            "terrace_seating": random.choice([False, False, True]),
            "guide_name": self._person(),
            "guide_role": random.choice(["Wine Guide", "Sommelier", "Assistant Winemaker", "Tasting Room Host", "Winemaker"]),
            "dietary_restrictions": visitor.get("dietary_restrictions", ["None"]),
            "allergy_notes": random.choice([None, None, "Nut allergy", "Gluten-free bread", "No shellfish", "Vegetarian menu"]),
            "designated_driver": random.choice([False, False, True]),
            "min_age_verified": random.choice([True, True, True, False]),
            "price_per_guest": unit,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "TASTE10", "MEMBER15"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "booking_channel": random.choice(["Website", "Phone", "Walk-in", "App", "Hotel Concierge", "Wine Club"]),
            "birthday_celebration": random.choice([False, False, True]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "wine_purchased_after": random.choice([False, True]),
            "notes": random.choice(["", "First wine tasting", "Birthday celebration", "Wine club referral", "Food pairing requested", "Sunset booking", "Private tasting"]),
            "status": status or ("completed" if day < date.today() else random.choice(["pending", "confirmed", "confirmed", "confirmed", "completed", "completed", "cancelled", "no_show"])),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Winery Tour Booking")
    def generate_winery_tour_booking(self, winery=None, visitor=None, tour_type=None, days_from_now=None, status=None):
        """Generates a winery tour booking with tour type, schedule, guide, group, pricing and status.

        Arguments:
        - ``winery`` (default ``None``): Optional winery value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tour_type`` (default ``None``): Optional tour type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``winery_id``, ``winery_name``, ``city``, ``visitor_id``, ``visitor_name``, ``visitor_phone``, ``tour_type``, ``tour_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``guests_count``, ``guide_name``, ``guide_language``, ``tour_stops``, ``tasting_included``, ``wines_tasted_count``, ``vineyard_walk``, ``cellar_visit``, ``harvest_demo``, ``photography_allowed``, ``private_tour``, ``hotel_pickup``, ``transport_included``, ``price_per_guest``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``checked_in``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Winery Tour Booking |
        """
        winery = winery or self.generate_winery()
        visitor = visitor or self.generate_winery_visitor(city=winery.get("city"))
        tour_type = tour_type or random.choice(self.TOUR_TYPES)
        if tour_type not in self.TOUR_TYPES:
            tour_type = "Classic Tour"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([9, 10, 11, 14, 15, 16, 17])
        duration = random.choice([45, 60, 90, 120, 180])
        guests = random.randint(1, 12)
        base = float(winery.get("private_tour_price", 500)) if "Private" in tour_type else float(winery.get("tour_price", 90))
        subtotal = round(base * guests if "Private" not in tour_type else base, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"wtb_{secrets.token_hex(5)}",
            "booking_reference": f"WTR-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "winery_id": winery.get("winery_id"),
            "winery_name": winery.get("name"),
            "city": winery.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "visitor_phone": visitor.get("phone"),
            "tour_type": tour_type,
            "tour_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "guests_count": guests,
            "guide_name": self._person(),
            "guide_language": random.choice(["Arabic", "English", "French", "Spanish"]),
            "tour_stops": random.sample(["Vineyard overlook", "Grape press area", "Fermentation room", "Barrel cellar", "Bottling line", "Tasting room", "Historic cellar", "Rose garden", "Panoramic terrace"], k=random.randint(3, 6)),
            "tasting_included": random.choice([True, True, False]),
            "wines_tasted_count": random.randint(0, 6),
            "vineyard_walk": "Vineyard" in tour_type or random.choice([False, True]),
            "cellar_visit": random.choice([True, True, False]),
            "harvest_demo": "Harvest" in tour_type or random.choice([False, False, True]),
            "photography_allowed": random.choice([True, True, False]),
            "private_tour": "Private" in tour_type,
            "hotel_pickup": random.choice([False, False, True]),
            "transport_included": random.choice([False, False, True]),
            "price_per_guest": base if "Private" not in tour_type else None,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid"]),
            "booking_channel": random.choice(["Website", "Phone", "Walk-in", "Hotel", "Tour Operator", "Wine Club"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "notes": random.choice(["", "First winery visit", "Sunset tour", "Harvest tour", "Private group", "Hotel pickup requested", "Photography tour"]),
            "status": status or ("completed" if day < date.today() else random.choice(["pending", "confirmed", "confirmed", "confirmed", "completed", "completed", "cancelled", "no_show"])),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Winery Wine Club Membership")
    def generate_winery_wine_club_membership(self, winery=None, visitor=None, tier=None, status=None):
        """Generates a winery wine club membership with tier, allocation, benefits, dates, payment and status.

        Arguments:
        - ``winery`` (default ``None``): Optional winery value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``winery_id``, ``winery_name``, ``city``, ``visitor_id``, ``visitor_name``, ``visitor_phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``bottles_per_release``, ``releases_per_year``, ``wine_discount_percent``, ``free_tastings_per_year``, ``free_tastings_used``, ``priority_event_access``, ``free_winery_tour``, ``member_only_releases``, ``free_shipping``, ``cellar_storage_included``, ``barrel_tasting_invitation``, ``free_glassware``, ``birthday_bottle``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Taster``, ``Enthusiast``, ``Connoisseur``, ``Collector``, ``Cellar Master``, ``Corporate``, ``VIP``.

        Example:
        | ${result}= | Generate Winery Wine Club Membership |
        """
        winery = winery or self.generate_winery()
        visitor = visitor or self.generate_winery_visitor(city=winery.get("city"))
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        price_map = {"Taster": 180, "Enthusiast": 350, "Connoisseur": 650, "Collector": 1200, "Cellar Master": 2400, "Corporate": 5000, "VIP": 1800}
        # monthly or per-release depending on tier
        price = round(float(price_map.get(tier, 350)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([90, 180, 365]))
        return {
            "membership_id": f"wyms_{secrets.token_hex(5)}",
            "membership_number": f"WCM-{random.randint(100000, 999999)}",
            "winery_id": winery.get("winery_id"),
            "winery_name": winery.get("name"),
            "city": winery.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "visitor_phone": visitor.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Quarterly", "Per Release", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "bottles_per_release": {"Taster": 2, "Enthusiast": 3, "Connoisseur": 6, "Collector": 12, "Cellar Master": 24, "Corporate": 36, "VIP": 12}.get(tier, 3),
            "releases_per_year": random.choice([2, 3, 4]),
            "wine_discount_percent": {"Taster": 5, "Enthusiast": 10, "Connoisseur": 15, "Collector": 20, "Cellar Master": 25, "Corporate": 20, "VIP": 25}.get(tier, 10),
            "free_tastings_per_year": {"Taster": 1, "Enthusiast": 2, "Connoisseur": 4, "Collector": 6, "Cellar Master": 999, "Corporate": 12, "VIP": 8}.get(tier, 2),
            "free_tastings_used": random.randint(0, 3),
            "priority_event_access": tier in ("Connoisseur", "Collector", "Cellar Master", "VIP"),
            "free_winery_tour": random.choice([True, True, False]),
            "member_only_releases": tier in ("Collector", "Cellar Master", "VIP") or random.choice([False, True]),
            "free_shipping": tier in ("Connoisseur", "Collector", "Cellar Master", "Corporate", "VIP") or random.choice([False, True]),
            "cellar_storage_included": tier in ("Collector", "Cellar Master"),
            "barrel_tasting_invitation": tier in ("Cellar Master", "VIP") or random.choice([False, False, True]),
            "free_glassware": random.choice([False, False, True]),
            "birthday_bottle": random.choice([True, True, False]),
            "loyalty_points": random.randint(0, 6000),
            "total_saved": round(random.uniform(0, 3500), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Wine collector", "Loves reserve reds", "VIP member", "Cellar Master", "Corporate gifting", "Collector allocation", "Wine club regular"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Winery Order")
    def generate_winery_order(self, winery=None, visitor=None, wines_count=None, status=None):
        """Generates a winery wine order with items, bottles, discounts, VAT, fulfillment, payment and status.

        Arguments:
        - ``winery`` (default ``None``): Optional winery value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``wines_count`` (default ``None``): Optional number of wines items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``winery_id``, ``winery_name``, ``city``, ``visitor_id``, ``visitor_name``, ``visitor_phone``, ``order_date``, ``items``, ``items_count``, ``bottles_count``, ``subtotal``, ``member_discount``, ``discount``, ``shipping_fee``, ``vat``, ``total``, ``currency``, ``fulfillment_method``, ``delivery_address``, ``gift_order``, ``gift_message``, ``gift_wrap``, ``payment_method``, ``payment_status``, ``order_channel``, ``staff_name``, ``loyalty_points_earned``, ``age_verified``, ``returned``, ``return_reason``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Winery Order |
        """
        winery = winery or self.generate_winery()
        visitor = visitor or self.generate_winery_visitor(city=winery.get("city"))
        count = int(wines_count) if wines_count is not None else random.randint(1, 5)
        items = []
        for _ in range(count):
            wine = self.generate_winery_wine(winery=winery)
            bottles = random.choice([1, 1, 2, 3, 6, 12])
            items.append({"wine": wine["name"], "vintage": wine["vintage"], "wine_type": wine["wine_type"], "sku": wine["sku"], "bottles": bottles, "unit_price": wine["bottle_price"], "line_total": round(bottles * wine["bottle_price"], 2)})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        member_discount = bool(visitor.get("has_membership", False))
        discount = round(subtotal * (0.15 if member_discount else random.choice([0.0, 0.0, 0.05])), 2)
        shipping = round(random.uniform(0, 120), 2)
        vat = round((subtotal - discount + shipping) * 0.15, 2)
        total = round(subtotal - discount + shipping + vat, 2)
        return {
            "order_id": f"wyord_{secrets.token_hex(5)}",
            "order_number": f"WO-{date.today().strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "winery_id": winery.get("winery_id"),
            "winery_name": winery.get("name"),
            "city": winery.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "visitor_phone": visitor.get("phone"),
            "order_date": date.today().isoformat(),
            "items": items,
            "items_count": len(items),
            "bottles_count": sum(i["bottles"] for i in items),
            "subtotal": subtotal,
            "member_discount": member_discount,
            "discount": discount,
            "shipping_fee": shipping,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "fulfillment_method": random.choice(["Tasting Room Pickup", "Home Delivery", "Shipping", "Local Delivery", "Wine Club Pickup"]),
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {winery.get('city')}" if random.choice([False, True]) else None,
            "gift_order": random.choice([False, False, True]),
            "gift_message": random.choice([None, None, "Enjoy this bottle!", "Happy anniversary", "Congratulations!", "With compliments"]) if random.choice([False, True]) else None,
            "gift_wrap": random.choice([False, False, True]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid"]),
            "order_channel": random.choice(["Tasting Room", "Website", "Phone", "Wine Club", "Hotel", "Event"]),
            "staff_name": self._person(),
            "loyalty_points_earned": int(total),
            "age_verified": random.choice([True, True, True, False]),
            "returned": random.choice([False, False, False, True]),
            "return_reason": random.choice([None, None, None, "Corked bottle", "Wrong vintage", "Changed mind"]),
            "status": status or random.choice(["pending", "confirmed", "ready_for_pickup", "shipped", "delivered", "completed", "completed", "cancelled", "returned"]),
            "notes": random.choice(["", "Gift order", "Wine club allocation", "Customer requested ice pack", "Shipping to Jeddah", "Tasting room pickup"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
        }

    @keyword("Generate Winery Invoice")
    def generate_winery_invoice(self, winery=None, order=None, visitor=None, discount_percent=None, status=None):
        """Generates a winery invoice with wine lines, shipping, discount, VAT, payment and status.

        Arguments:
        - ``winery`` (default ``None``): Optional winery value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``winery_id``, ``winery_name``, ``city``, ``order_id``, ``order_number``, ``visitor_id``, ``visitor_name``, ``visitor_phone``, ``billing_email``, ``invoice_date``, ``due_date``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``member_discount_applied``, ``gift_receipt``, ``tax_invoice``, ``vat_number``, ``prepared_by``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Winery Invoice |
        """
        winery = winery or self.generate_winery()
        order = order or self.generate_winery_order(winery=winery)
        visitor = visitor or {"visitor_id": order.get("visitor_id"), "name": order.get("visitor_name"), "phone": order.get("visitor_phone")}
        lines = []
        for item in order.get("items", []) or [{"wine": "Desert Ruby", "vintage": 2022, "bottles": 1, "unit_price": 120.0, "line_total": 120.0}]:
            lines.append({"description": f"{item.get('wine')} {item.get('vintage')} x {item.get('bottles')} bottle(s)", "quantity": int(item.get("bottles", 1)), "unit_price": float(item.get("unit_price", 0)), "line_total": float(item.get("line_total", 0))})
        shipping = float(order.get("shipping_fee", 0) or 0)
        if shipping > 0:
            lines.append({"description": "Shipping", "quantity": 1, "unit_price": shipping, "line_total": round(shipping, 2)})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0, 15.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"wyinv_{secrets.token_hex(5)}",
            "invoice_number": f"WYI-{today.year}-{random.randint(100000, 999999)}",
            "winery_id": winery.get("winery_id"),
            "winery_name": winery.get("name"),
            "city": winery.get("city"),
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "visitor_phone": visitor.get("phone"),
            "billing_email": f"billing_{secrets.token_hex(3)}@example.sa",
            "invoice_date": today.isoformat(),
            "due_date": today.isoformat(),
            "lines": lines,
            "lines_count": len(lines),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account", "Bank Transfer"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "member_discount_applied": bool(order.get("member_discount", False)),
            "gift_receipt": bool(order.get("gift_order", False)),
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "prepared_by": self._person(),
            "status": status or random.choice(["draft", "issued", "sent", "partial", "paid", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Thank you for visiting our winery", "Wine club discount applied", "Shipping included", "Paid at tasting room", "Gift order"]),
        }
