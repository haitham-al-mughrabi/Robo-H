import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DistilleryDataGenerator:
    """
    Robot Framework library for distillery test data: distilleries, spirits,
    visitors, tasting bookings, tour bookings, barrel records, club memberships
    and orders.

    Examples:
    | ${distillery}= | Generate Distillery | city=Riyadh |
    | ${spirit}= | Generate Distillery Spirit | distillery=${distillery} |
    | ${booking}= | Generate Distillery Tasting Booking | distillery=${distillery} | visitor=${visitor} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SPIRIT_TYPES = ["Single Malt", "Blended Whisky", "Bourbon", "Rye Whiskey", "Gin", "London Dry Gin", "Vodka", "Rum", "Dark Rum", "Arak", "Cognac", "Brandy", "Tequila", "Mezcal", "Liqueur", "Absinthe"]
    BARREL_TYPES = ["American Oak", "French Oak", "Ex-Bourbon", "Ex-Sherry", "Ex-Wine", "New Charred Oak", "Ex-Rum", "Japanese Mizunara", "Chestnut", "Stainless Steel Tank"]
    BARREL_SIZES = ["Barrel 200L", "Hogshead 250L", "Butt 500L", "Puncheon 500L", "Quarter Cask 125L", "Pipe 650L", "Tank 1000L"]
    SPIRIT_AGING = ["Unaged", "3 Years", "5 Years", "8 Years", "10 Years", "12 Years", "15 Years", "18 Years", "21 Years", "25 Years", "30 Years"]
    VISITOR_TYPES = ["Individual", "Couple", "Group", "Tourist", "VIP", "Club Member", "Corporate Group", "Trade Buyer"]
    TOUR_TYPES = ["Classic Distillery Tour", "Premium Tour", "Private Tour", "Barrel Room Tour", "Masterclass", "Tasting Only", "Cask Experience", "Whisky & Chocolate Pairing"]
    MEMBERSHIP_TIERS = ["Friend", "Member", "Patron", "Collector", "Founders Club", "Trade", "VIP"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    DISTILLERY_NAMES = ["Desert Still Distillery", "AlUla Spirits", "Cedar Oak Distillery", "Golden Dunes Distillery", "Oasis Distilling Co.", "Crimson Barrel Distillery", "Highland Riyadh Distillery", "Copper Still House"]
    SPIRIT_NAMES = ["Desert Reserve", "Golden Cask", "Black Barrel", "Cedar Oak Single Malt", "Oasis Gin", "Copper Pot", "Old Dunes", "Sahara Smoke", "Royal Cask", "Midnight Rye", "Coral Vodka", "Master's Blend"]
    TASTING_NOTES = ["smoky oak with honey", "vanilla and caramel", "spiced rye and orange peel", "juniper and citrus", "dried fruit and cinnamon", "toffee and baking spice", "pepper and dark chocolate", "floral with vanilla finish"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(DistilleryDataGenerator.FIRST_NAMES)} {random.choice(DistilleryDataGenerator.LAST_NAMES)}"

    @keyword("Get Distillery Spirit Types")
    def get_distillery_spirit_types(self):
        """Returns supported distillery spirit types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Distillery Spirit Types |
        """
        return list(self.SPIRIT_TYPES)

    @keyword("Get Distillery Barrel Types")
    def get_distillery_barrel_types(self):
        """Returns supported distillery barrel types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Distillery Barrel Types |
        """
        return list(self.BARREL_TYPES)

    @keyword("Generate Distillery")
    def generate_distillery(self, name=None, city=None, status=None):
        """Generates a distillery with stills, barrel warehouse, spirits, tours, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``distillery_id``, ``distillery_code``, ``name``, ``owner_name``, ``master_distiller``, ``visitor_center_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``opened_year``, ``site_area_sqm``, ``warehouse_count``, ``stills_count``, ``still_types``, ``still_capacity_liters``, ``mash_tuns``, ``fermentation_tanks``, ``barrels_count``, ``barrel_types``, ``spirit_types``, ``spirits_count``, ``annual_liters``, ``grain_source``, ``water_source``, ``floor_malting``, ``hand_mashed``, ``visitor_center``, ``tasting_bar``, ``restaurant``, ``cafe``, ``gift_shop``, ``barrel_room``, ``private_tasting_rooms``, ``tours_daily``, ``tour_types``, ``classic_tour_price``, ``premium_tour_price``, ``private_tour_price``, ``masterclass_price``, ``tasting_price``, ``club_monthly_price``, ``currency``, ``awards_count``, ``rating``, ``reviews_count``, ``tour_languages``, ``online_booking``, ``walk_ins_welcome``, ``parking_spaces``, ``wheelchair_accessible``, ``staff_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Distillery |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.DISTILLERY_NAMES)} {city}"
        return {
            "distillery_id": f"dstl_{secrets.token_hex(4)}",
            "distillery_code": f"DS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "master_distiller": self._person(),
            "visitor_center_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@distillery.example.sa",
            "website": f"https://www.distillery_{secrets.token_hex(2)}.example.sa",
            "opened_year": random.randint(2000, 2024),
            "site_area_sqm": round(random.uniform(500, 40000), 1),
            "warehouse_count": random.randint(1, 8),
            "stills_count": random.randint(1, 12),
            "still_types": random.sample(["Copper pot still", "Column still", "Hybrid still", "Carter head", "Doubtful still"], k=random.randint(1, 3)),
            "still_capacity_liters": random.randint(500, 15000),
            "mash_tuns": random.randint(1, 6),
            "fermentation_tanks": random.randint(2, 20),
            "barrels_count": random.randint(100, 20000),
            "barrel_types": random.sample(self.BARREL_TYPES, k=random.randint(3, 7)),
            "spirit_types": random.sample(self.SPIRIT_TYPES, k=random.randint(4, 9)),
            "spirits_count": random.randint(3, 30),
            "annual_liters": random.randint(5000, 800000),
            "grain_source": random.choice(["Local barley", "Imported barley", "Corn and rye", "Wheat", "Sugarcane molasses", "Grapes", "Dates and botanicals", "Mixed grains"]),
            "water_source": random.choice(["Filtered local water", "Mountain spring", "Deep well", "Desert aquifer"]),
            "floor_malting": random.choice([False, False, True]),
            "hand_mashed": random.choice([True, True, False]),
            "visitor_center": random.choice([True, True, False]),
            "tasting_bar": random.choice([True, True, False]),
            "restaurant": random.choice([False, False, True]),
            "cafe": random.choice([True, False]),
            "gift_shop": random.choice([True, True, False]),
            "barrel_room": random.choice([True, True, False]),
            "private_tasting_rooms": random.randint(0, 4),
            "tours_daily": random.choice([1, 2, 3, 4, 6]),
            "tour_types": random.sample(self.TOUR_TYPES, k=random.randint(3, 6)),
            "classic_tour_price": round(random.uniform(70, 160), 2),
            "premium_tour_price": round(random.uniform(150, 300), 2),
            "private_tour_price": round(random.uniform(350, 900), 2),
            "masterclass_price": round(random.uniform(250, 700), 2),
            "tasting_price": round(random.uniform(80, 220), 2),
            "club_monthly_price": round(random.uniform(200, 800), 2),
            "currency": "SAR",
            "awards_count": random.randint(0, 60),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "reviews_count": random.randint(10, 2000),
            "tour_languages": random.sample(["Arabic", "English", "French", "Spanish"], k=random.randint(1, 3)),
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "parking_spaces": random.randint(10, 200),
            "wheelchair_accessible": random.choice([True, True, False]),
            "staff_count": random.randint(8, 100),
            "opening_hours": random.choice(["09:00-20:00", "10:00-22:00", "09:00-18:00", "10:00-21:00", "11:00-22:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Award-winning single malt", "Great barrel room", "Whisky and chocolate pairing", "Private cask program", "Master distiller tours", "Historic copper stills"]),
        }

    @keyword("Generate Distillery Spirit")
    def generate_distillery_spirit(self, distillery=None, spirit_type=None, status=None):
        """Generates a distillery spirit with aging, cask, ABV, tasting notes, stock, price and status.

        Arguments:
        - ``distillery`` (default ``None``): Optional distillery value; the default or a generated value is used when omitted.
        - ``spirit_type`` (default ``None``): Optional spirit type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``spirit_id``, ``sku``, ``name``, ``spirit_type``, ``distillery_id``, ``distillery_name``, ``city``, ``batch_number``, ``cask_number``, ``bottle_number``, ``age_statement``, ``age_years``, ``abv_percent``, ``barrel_type``, ``barrel_size``, ``barrel_char_level``, ``barrel_fill_date``, ``bottling_date``, ``chill_filtered``, ``natural_color``, ``cask_strength``, ``peated``, ``peat_ppm``, ``volume_ml``, ``tasting_notes``, ``aroma_notes``, ``finish``, ``limited_edition``, ``bottles_produced``, ``awards``, ``rating``, ``reviews_count``, ``stock_quantity``, ``reserved_quantity``, ``reorder_level``, ``bottle_price``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Distillery Spirit |
        """
        distillery = distillery or self.generate_distillery()
        spirit_type = spirit_type or random.choice(distillery.get("spirit_types", self.SPIRIT_TYPES))
        if spirit_type not in self.SPIRIT_TYPES:
            spirit_type = "Single Malt"
        aging = random.choice(self.SPIRIT_AGING)
        if "Unaged" in spirit_type or spirit_type in ("Vodka", "Gin", "London Dry Gin", "Arak"):
            aging = "Unaged"
        stock = random.randint(0, 400)
        price = round(random.uniform(90, 4500), 2)
        return {
            "spirit_id": f"dssp_{secrets.token_hex(4)}",
            "sku": f"SPIRIT-{random.randint(10000, 99999)}",
            "name": random.choice(self.SPIRIT_NAMES),
            "spirit_type": spirit_type,
            "distillery_id": distillery.get("distillery_id"),
            "distillery_name": distillery.get("name"),
            "city": distillery.get("city"),
            "batch_number": f"SB-{random.randint(1000, 9999)}",
            "cask_number": f"C-{random.randint(10000, 99999)}",
            "bottle_number": random.randint(1, 1200),
            "age_statement": aging,
            "age_years": int(aging.split()[0]) if aging[0].isdigit() else 0,
            "abv_percent": round(random.uniform(38.0, 62.0), 1) if spirit_type != "Arak" else round(random.uniform(40.0, 55.0), 1),
            "barrel_type": random.choice(distillery.get("barrel_types", self.BARREL_TYPES)),
            "barrel_size": random.choice(self.BARREL_SIZES),
            "barrel_char_level": random.choice(["None", "Light char", "Medium char", "Heavy char", "Alligator char"]),
            "barrel_fill_date": (date.today() - timedelta(days=random.randint(100, 12000))).isoformat(),
            "bottling_date": (date.today() - timedelta(days=random.randint(0, 365))).isoformat() if random.choice([False, True]) else None,
            "chill_filtered": random.choice([True, True, False]),
            "natural_color": random.choice([True, True, False]),
            "cask_strength": random.choice([False, False, True]),
            "peated": random.choice([False, False, True]),
            "peat_ppm": random.choice([0, 0, 10, 20, 30, 40, 50]) if random.choice([False, True]) else 0,
            "volume_ml": random.choice([50, 200, 375, 500, 700, 750, 1000, 1500]),
            "tasting_notes": random.choice(self.TASTING_NOTES),
            "aroma_notes": random.sample(["Vanilla", "Caramel", "Smoke", "Honey", "Citrus", "Oak", "Spice", "Dried fruit", "Floral", "Pepper"], k=random.randint(2, 5)),
            "finish": random.choice(["Short", "Medium", "Long", "Very long", "Warming", "Dry"]),
            "limited_edition": random.choice([False, False, True]),
            "bottles_produced": random.randint(100, 20000),
            "awards": random.sample(["Gold Medal", "Silver Medal", "Best Single Malt", "World Whisky Award", "Master Medal", "Editor's Choice"], k=random.randint(0, 3)),
            "rating": round(random.uniform(3.7, 5.0), 1),
            "reviews_count": random.randint(0, 900),
            "stock_quantity": stock,
            "reserved_quantity": random.randint(0, stock),
            "reorder_level": random.randint(5, 20),
            "bottle_price": price,
            "currency": "SAR",
            "status": status or random.choice(["in_stock", "in_stock", "in_stock", "limited", "low_stock", "out_of_stock", "released", "archived"]),
            "notes": random.choice(["", "Cask strength", "Limited release", "Master distiller's pick", "Award winner", "Smooth finish", "Smoky character", "Barrel exclusive"]),
        }

    @keyword("Generate Distillery Visitor")
    def generate_distillery_visitor(self, name=None, city=None, status=None):
        """Generates a distillery visitor with preferences, group details, membership, contacts and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_number``, ``name``, ``gender``, ``age``, ``phone``, ``email``, ``city``, ``district``, ``nationality``, ``visitor_type``, ``spirit_preference``, ``favorite_distillery``, ``experience_level``, ``prefers_tasting_only``, ``preferred_tour``, ``prefers_cask_strength``, ``prefers_peated``, ``preferred_language``, ``group_size``, ``group_type``, ``designated_driver``, ``dietary_restrictions``, ``collects_whisky``, ``owns_whisky_cask``, ``cask_ownership_number``, ``has_membership``, ``membership_tier``, ``visits_count``, ``last_visit_date``, ``total_spend``, ``favorite_spirit``, ``preferred_contact``, ``newsletter_subscribed``, ``birthday``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Distillery Visitor |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        return {
            "visitor_id": f"dsvs_{secrets.token_hex(4)}",
            "visitor_number": f"DVS-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": random.randint(21, 75),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"visitor_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "nationality": random.choice(["Saudi", "Saudi", "Saudi", "Egyptian", "Lebanese", "Jordanian", "British", "French", "American"]),
            "visitor_type": random.choice(self.VISITOR_TYPES),
            "spirit_preference": random.choice(self.SPIRIT_TYPES),
            "favorite_distillery": random.choice(self.DISTILLERY_NAMES),
            "experience_level": random.choice(["Beginner", "Beginner", "Intermediate", "Enthusiast", "Collector", "Expert"]),
            "prefers_tasting_only": random.choice([False, False, True]),
            "preferred_tour": random.choice(self.TOUR_TYPES),
            "prefers_cask_strength": random.choice([False, True]),
            "prefers_peated": random.choice([False, True]),
            "preferred_language": random.choice(["Arabic", "English", "French"]),
            "group_size": random.randint(1, 10),
            "group_type": random.choice(["Solo", "Couple", "Friends", "Family", "Corporate", "Trade"]),
            "designated_driver": random.choice([False, False, True]),
            "dietary_restrictions": random.sample(["None", "None", "Vegetarian", "Vegan", "Gluten-free", "Nut allergy"], k=random.randint(1, 2)),
            "collects_whisky": random.choice([False, False, True]),
            "owns_whisky_cask": random.choice([False, False, True]),
            "cask_ownership_number": f"CAS-{random.randint(10000, 99999)}" if random.choice([False, True]) else None,
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "visits_count": random.randint(0, 25),
            "last_visit_date": (date.today() - timedelta(days=random.randint(1, 200))).isoformat() if random.choice([False, True]) else None,
            "total_spend": round(random.uniform(0, 15000), 2),
            "favorite_spirit": random.choice(self.SPIRIT_NAMES),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "newsletter_subscribed": random.choice([True, True, False]),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "referral_source": random.choice(["Walk-in", "Friend", "Website", "Instagram", "Hotel", "Masterclass", "Trade event"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "new", "vip", "inactive"]),
            "notes": random.choice(["", "Whisky collector", "Loves peated whisky", "Private cask owner", "Club member", "Trade buyer", "First visit", "Gin enthusiast"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
        }

    @keyword("Generate Distillery Tasting Booking")
    def generate_distillery_tasting_booking(self, distillery=None, visitor=None, days_from_now=None, status=None):
        """Generates a distillery tasting booking with tasting flights, guests, guide, schedule, pricing and status.

        Arguments:
        - ``distillery`` (default ``None``): Optional distillery value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``distillery_id``, ``distillery_name``, ``city``, ``visitor_id``, ``visitor_name``, ``visitor_phone``, ``tasting_type``, ``booking_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``guests_count``, ``spirits_count``, ``spirits``, ``spirit_types``, ``food_pairing_included``, ``pairing_description``, ``private_room``, ``barrel_room_visit``, ``guide_name``, ``guide_role``, ``dietary_restrictions``, ``designated_driver``, ``min_age_verified``, ``price_per_guest``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_paid``, ``booking_channel``, ``bottle_purchased_after``, ``checked_in``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Distillery Tasting Booking |
        """
        distillery = distillery or self.generate_distillery()
        visitor = visitor or self.generate_distillery_visitor(city=distillery.get("city"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(11, 20)
        guests = random.randint(1, 8)
        tasting_type = random.choice(["Classic Flight", "Premium Flight", "Single Malt Flight", "Barrel Room Tasting", "Whisky & Chocolate", "Private Tasting", "Masterclass"])
        price_map = {"Classic Flight": float(distillery.get("tasting_price", 120)), "Premium Flight": float(distillery.get("premium_tour_price", 220)) * 0.8, "Single Malt Flight": float(distillery.get("premium_tour_price", 220)), "Barrel Room Tasting": float(distillery.get("private_tour_price", 500)) * 0.6, "Whisky & Chocolate": float(distillery.get("masterclass_price", 350)), "Private Tasting": float(distillery.get("private_tour_price", 500)), "Masterclass": float(distillery.get("masterclass_price", 350))}
        unit = round(price_map.get(tasting_type, 150), 2)
        subtotal = round(unit * guests, 2) if tasting_type != "Private Tasting" else round(unit + max(0, guests - 2) * 100, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"dtbk_{secrets.token_hex(5)}",
            "booking_reference": f"DTB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "distillery_id": distillery.get("distillery_id"),
            "distillery_name": distillery.get("name"),
            "city": distillery.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "visitor_phone": visitor.get("phone"),
            "tasting_type": tasting_type,
            "booking_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=random.choice([60, 75, 90, 120, 180]))),
            "duration_minutes": random.choice([60, 75, 90, 120, 180]),
            "guests_count": guests,
            "spirits_count": random.randint(3, 8),
            "spirits": random.sample(self.SPIRIT_NAMES, k=random.randint(3, 6)),
            "spirit_types": random.sample(self.SPIRIT_TYPES, k=random.randint(2, 4)),
            "food_pairing_included": "Chocolate" in tasting_type or random.choice([False, True]),
            "pairing_description": random.choice(["Dark chocolate truffles", "Cheese board", "Smoked almonds", "Charcuterie", "None"]),
            "private_room": "Private" in tasting_type or random.choice([False, False, True]),
            "barrel_room_visit": "Barrel" in tasting_type or random.choice([False, True]),
            "guide_name": self._person(),
            "guide_role": random.choice(["Tasting Guide", "Brand Ambassador", "Distiller", "Master Distiller", "Visitor Host"]),
            "dietary_restrictions": visitor.get("dietary_restrictions", ["None"]),
            "designated_driver": random.choice([False, False, True]),
            "min_age_verified": random.choice([True, True, True, False]),
            "price_per_guest": unit,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "DRAM10", "MEMBER15"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "booking_channel": random.choice(["Website", "Phone", "Walk-in", "App", "Hotel Concierge", "Club"]),
            "bottle_purchased_after": random.choice([False, True]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "notes": random.choice(["", "First tasting", "Whisky & chocolate pairing", "Private group", "Birthday visit", "Barrel room requested", "Masterclass"]),
            "status": status or ("completed" if day < date.today() else random.choice(["pending", "confirmed", "confirmed", "confirmed", "completed", "completed", "cancelled", "no_show"])),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Distillery Tour Booking")
    def generate_distillery_tour_booking(self, distillery=None, visitor=None, tour_type=None, days_from_now=None, status=None):
        """Generates a distillery tour booking with tour type, guide, stops, schedule, pricing and status.

        Arguments:
        - ``distillery`` (default ``None``): Optional distillery value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tour_type`` (default ``None``): Optional tour type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``distillery_id``, ``distillery_name``, ``city``, ``visitor_id``, ``visitor_name``, ``visitor_phone``, ``tour_type``, ``tour_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``guests_count``, ``guide_name``, ``guide_role``, ``guide_language``, ``tour_stops``, ``tasting_included``, ``spirits_tasted_count``, ``barrel_room_access``, ``cask_experience``, ``whisky_chocolate_pairing``, ``masterclass``, ``private_tour``, ``photography_allowed``, ``hotel_pickup``, ``transport_included``, ``price_per_guest``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``checked_in``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Distillery Tour Booking |
        """
        distillery = distillery or self.generate_distillery()
        visitor = visitor or self.generate_distillery_visitor(city=distillery.get("city"))
        tour_type = tour_type or random.choice(distillery.get("tour_types", self.TOUR_TYPES))
        if tour_type not in self.TOUR_TYPES:
            tour_type = "Classic Distillery Tour"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([9, 10, 11, 14, 15, 16, 17])
        duration = random.choice([45, 60, 90, 120])
        guests = random.randint(1, 10)
        base = float(distillery.get("private_tour_price", 500)) if "Private" in tour_type else float(distillery.get("premium_tour_price", 200)) if "Premium" in tour_type or "Masterclass" in tour_type or "Cask" in tour_type else float(distillery.get("classic_tour_price", 100))
        subtotal = round(base * guests if "Private" not in tour_type else base, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"dtb_{secrets.token_hex(5)}",
            "booking_reference": f"DTR-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "distillery_id": distillery.get("distillery_id"),
            "distillery_name": distillery.get("name"),
            "city": distillery.get("city"),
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
            "guide_role": random.choice(["Distillery Guide", "Brand Ambassador", "Distiller", "Master Distiller", "Visitor Host"]),
            "guide_language": random.choice(["Arabic", "English", "French", "Spanish"]),
            "tour_stops": random.sample(["Mash tun room", "Fermentation hall", "Copper still house", "Cut point viewing", "Barrel filling station", "Barrel warehouse", "Bottling line", "Tasting bar", "Historic dunnage warehouse"], k=random.randint(3, 6)),
            "tasting_included": random.choice([True, True, False]),
            "spirits_tasted_count": random.randint(0, 6),
            "barrel_room_access": random.choice([True, True, False]),
            "cask_experience": "Cask" in tour_type or random.choice([False, False, True]),
            "whisky_chocolate_pairing": "Chocolate" in tour_type or random.choice([False, False, True]),
            "masterclass": "Masterclass" in tour_type,
            "private_tour": "Private" in tour_type,
            "photography_allowed": random.choice([True, True, False]),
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
            "booking_channel": random.choice(["Website", "Phone", "Walk-in", "Hotel", "Tour Operator", "Club"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "notes": random.choice(["", "First distillery tour", "Private group", "Cask experience", "Masterclass", "Hotel pickup", "Barrel room tour"]),
            "status": status or ("completed" if day < date.today() else random.choice(["pending", "confirmed", "confirmed", "confirmed", "completed", "completed", "cancelled", "no_show"])),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Distillery Barrel Record")
    def generate_distillery_barrel_record(self, distillery=None, spirit_type=None, status=None):
        """Generates a barrel/cask record with cask details, fill, angel's share, samples, location and status.

        Arguments:
        - ``distillery`` (default ``None``): Optional distillery value; the default or a generated value is used when omitted.
        - ``spirit_type`` (default ``None``): Optional spirit type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``barrel_id``, ``cask_number``, ``distillery_id``, ``distillery_name``, ``city``, ``spirit_type``, ``barrel_type``, ``barrel_size``, ``capacity_liters``, ``fill_date``, ``fill_proof``, ``current_abv_percent``, ``age_years``, ``angel_share_percent``, ``remaining_liters``, ``warehouse``, ``rick``, ``row``, ``position``, ``char_level``, ``previous_contents``, ``cooper``, ``cooperage_country``, ``private_cask``, ``owner_name``, ``samples_taken``, ``last_sample_date``, ``last_topped_up_date``, ``leak_detected``, ``leak_notes``, ``planned_bottling_year``, ``estimated_bottles``, ``quality_rating``, ``tasting_notes``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Distillery Barrel Record |
        """
        distillery = distillery or self.generate_distillery()
        spirit_type = spirit_type or random.choice(distillery.get("spirit_types", self.SPIRIT_TYPES))
        fill_date = date.today() - timedelta(days=random.randint(180, 12000))
        fill_liters = random.choice([125, 200, 250, 500, 650])
        angel_share = round(random.uniform(2, 18), 1)
        remaining = round(fill_liters * (1 - angel_share / 100.0), 1)
        return {
            "barrel_id": f"dsbr_{secrets.token_hex(4)}",
            "cask_number": f"C-{random.randint(10000, 99999)}",
            "distillery_id": distillery.get("distillery_id"),
            "distillery_name": distillery.get("name"),
            "city": distillery.get("city"),
            "spirit_type": spirit_type,
            "barrel_type": random.choice(distillery.get("barrel_types", self.BARREL_TYPES)),
            "barrel_size": random.choice(self.BARREL_SIZES),
            "capacity_liters": fill_liters,
            "fill_date": fill_date.isoformat(),
            "fill_proof": round(random.uniform(55, 70), 1),
            "current_abv_percent": round(random.uniform(48, 65), 1),
            "age_years": round((date.today() - fill_date).days / 365.0, 1),
            "angel_share_percent": angel_share,
            "remaining_liters": remaining,
            "warehouse": random.choice(["Warehouse A", "Warehouse B", "Warehouse C", "Dunnage 1", "Dunnage 2", "Rack House 1"]),
            "rick": random.randint(1, 30),
            "row": random.choice(["A", "B", "C", "D", "E", "F"]),
            "position": random.choice(["Top", "Middle", "Bottom"]),
            "char_level": random.choice(["None", "Light", "Medium", "Heavy", "Alligator"]),
            "previous_contents": random.choice(["New oak", "Bourbon", "Sherry", "Port", "Wine", "Rum", "Whisky"]),
            "cooper": random.choice(["Local Cooperage", "Speyside Cooperage", "Independent Stave", "Canton Cooperage", "French Cooperage"]),
            "cooperage_country": random.choice(["Saudi Arabia", "USA", "Scotland", "France", "Spain", "Japan"]),
            "private_cask": random.choice([False, False, True]),
            "owner_name": self._person() if random.choice([False, True]) else None,
            "samples_taken": random.randint(0, 12),
            "last_sample_date": (date.today() - timedelta(days=random.randint(5, 180))).isoformat(),
            "last_topped_up_date": (date.today() - timedelta(days=random.randint(30, 300))).isoformat() if random.choice([False, True]) else None,
            "leak_detected": random.choice([False, False, False, True]),
            "leak_notes": random.choice([None, None, None, "Small seep at bung", "Loose hoop", "Minor evaporation"]),
            "planned_bottling_year": date.today().year + random.randint(0, 12),
            "estimated_bottles": int(remaining / 0.75) if remaining > 0 else 0,
            "quality_rating": random.choice(["Excellent", "Excellent", "Good", "Good", "Average", "Exceptional"]),
            "tasting_notes": random.choice(self.TASTING_NOTES),
            "currency": "SAR",
            "status": status or random.choice(["maturing", "maturing", "maturing", "ready_for_bottling", "sampled", "topped_up", "reserved", "bottled", "empty", "damaged"]),
            "notes": random.choice(["", "Private cask", "Exceptional cask", "Ready for bottling soon", "Top up completed", "Sample taken for tasting", "Warehouse favorite"]),
        }

    @keyword("Generate Distillery Club Membership")
    def generate_distillery_club_membership(self, distillery=None, visitor=None, tier=None, status=None):
        """Generates a distillery club membership with tier, allocation, benefits, dates, payment and status.

        Arguments:
        - ``distillery`` (default ``None``): Optional distillery value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``distillery_id``, ``distillery_name``, ``city``, ``visitor_id``, ``visitor_name``, ``visitor_phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``bottles_per_release``, ``releases_per_year``, ``bottle_discount_percent``, ``free_tastings_per_year``, ``free_tastings_used``, ``priority_event_access``, ``member_only_bottles``, ``free_distillery_tour``, ``cask_ownership_eligible``, ``barrel_room_access``, ``free_shipping``, ``birthday_dram``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Friend``, ``Member``, ``Patron``, ``Collector``, ``Founders Club``, ``Trade``, ``VIP``.

        Example:
        | ${result}= | Generate Distillery Club Membership |
        """
        distillery = distillery or self.generate_distillery()
        visitor = visitor or self.generate_distillery_visitor(city=distillery.get("city"))
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        price_map = {"Friend": 199, "Member": 399, "Patron": 699, "Collector": 1299, "Founders Club": 2999, "Trade": 1999, "VIP": 2499}
        price = round(float(price_map.get(tier, 399)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([90, 180, 365]))
        return {
            "membership_id": f"dsms_{secrets.token_hex(5)}",
            "membership_number": f"DSC-{random.randint(100000, 999999)}",
            "distillery_id": distillery.get("distillery_id"),
            "distillery_name": distillery.get("name"),
            "city": distillery.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "visitor_phone": visitor.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Quarterly", "Annual", "Per Release", "One-time"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "bottles_per_release": {"Friend": 1, "Member": 2, "Patron": 4, "Collector": 6, "Founders Club": 12, "Trade": 12, "VIP": 8}.get(tier, 2),
            "releases_per_year": random.choice([2, 3, 4]),
            "bottle_discount_percent": {"Friend": 5, "Member": 10, "Patron": 15, "Collector": 20, "Founders Club": 25, "Trade": 30, "VIP": 25}.get(tier, 10),
            "free_tastings_per_year": {"Friend": 1, "Member": 2, "Patron": 4, "Collector": 6, "Founders Club": 999, "Trade": 8, "VIP": 8}.get(tier, 2),
            "free_tastings_used": random.randint(0, 3),
            "priority_event_access": tier in ("Patron", "Collector", "Founders Club", "VIP"),
            "member_only_bottles": tier in ("Collector", "Founders Club", "VIP") or random.choice([False, True]),
            "free_distillery_tour": random.choice([True, True, False]),
            "cask_ownership_eligible": tier in ("Collector", "Founders Club", "Trade", "VIP"),
            "barrel_room_access": tier in ("Collector", "Founders Club", "VIP") or random.choice([False, True]),
            "free_shipping": tier in ("Patron", "Collector", "Founders Club", "Trade", "VIP") or random.choice([False, True]),
            "birthday_dram": random.choice([True, True, False]),
            "loyalty_points": random.randint(0, 6000),
            "total_saved": round(random.uniform(0, 3000), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Whisky collector", "Private cask owner", "Founders Club", "Trade account", "VIP member", "Loves single malts"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Distillery Order")
    def generate_distillery_order(self, distillery=None, visitor=None, bottles_count=None, status=None):
        """Generates a distillery order with bottles, pricing, discount, shipping, VAT, payment and status.

        Arguments:
        - ``distillery`` (default ``None``): Optional distillery value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``bottles_count`` (default ``None``): Optional number of bottles items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``distillery_id``, ``distillery_name``, ``city``, ``visitor_id``, ``visitor_name``, ``visitor_phone``, ``order_date``, ``items``, ``items_count``, ``bottles_count``, ``subtotal``, ``member_discount``, ``discount``, ``shipping_fee``, ``vat``, ``total``, ``currency``, ``fulfillment_method``, ``delivery_address``, ``gift_order``, ``gift_message``, ``gift_packaging``, ``payment_method``, ``payment_status``, ``order_channel``, ``staff_name``, ``loyalty_points_earned``, ``age_verified``, ``returned``, ``return_reason``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Distillery Order |
        """
        distillery = distillery or self.generate_distillery()
        visitor = visitor or self.generate_distillery_visitor(city=distillery.get("city"))
        count = int(bottles_count) if bottles_count is not None else random.randint(1, 4)
        items = []
        for _ in range(count):
            spirit = self.generate_distillery_spirit(distillery=distillery)
            qty = random.choice([1, 1, 2, 3, 6])
            items.append({"spirit": spirit["name"], "spirit_type": spirit["spirit_type"], "age_statement": spirit["age_statement"], "sku": spirit["sku"], "quantity": qty, "unit_price": spirit["bottle_price"], "line_total": round(qty * spirit["bottle_price"], 2)})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        member = bool(visitor.get("has_membership", False))
        discount = round(subtotal * (0.15 if member else random.choice([0.0, 0.0, 0.05])), 2)
        shipping = round(random.uniform(0, 100), 2)
        vat = round((subtotal - discount + shipping) * 0.15, 2)
        total = round(subtotal - discount + shipping + vat, 2)
        return {
            "order_id": f"dsord_{secrets.token_hex(5)}",
            "order_number": f"DSO-{date.today().strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "distillery_id": distillery.get("distillery_id"),
            "distillery_name": distillery.get("name"),
            "city": distillery.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "visitor_phone": visitor.get("phone"),
            "order_date": date.today().isoformat(),
            "items": items,
            "items_count": len(items),
            "bottles_count": sum(i["quantity"] for i in items),
            "subtotal": subtotal,
            "member_discount": member,
            "discount": discount,
            "shipping_fee": shipping,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "fulfillment_method": random.choice(["Visitor Center Pickup", "Home Delivery", "Shipping", "Local Delivery", "Club Release Pickup", "Trade Delivery"]),
            "delivery_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {distillery.get('city')}" if random.choice([False, True]) else None,
            "gift_order": random.choice([False, False, True]),
            "gift_message": random.choice([None, None, "Slàinte!", "Enjoy this dram", "Happy birthday", "Congratulations!"]) if random.choice([False, True]) else None,
            "gift_packaging": random.choice([False, False, True]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid"]),
            "order_channel": random.choice(["Visitor Center", "Website", "Phone", "Club", "Hotel", "Event"]),
            "staff_name": self._person(),
            "loyalty_points_earned": int(total),
            "age_verified": random.choice([True, True, True, False]),
            "returned": random.choice([False, False, False, True]),
            "return_reason": random.choice([None, None, None, "Damaged seal", "Wrong bottle", "Changed mind"]),
            "status": status or random.choice(["pending", "confirmed", "ready_for_pickup", "shipped", "delivered", "completed", "completed", "cancelled", "returned"]),
            "notes": random.choice(["", "Gift order", "Club allocation", "Collector bottle", "Shipping to Dammam", "Visitor center pickup", "Limited release"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
        }
