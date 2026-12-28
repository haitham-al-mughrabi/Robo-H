import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CoffeeDataGenerator:
    """
    Robot Framework library for coffee-shop/roastery test data: coffee beans,
    roast profiles, brew recipes, cafe orders, baristas, subscriptions and
    cupping sessions.

    Examples:
    | ${bean}= | Generate Coffee Bean | origin="Ethiopia" |
    | ${order}= | Generate Cafe Order | items_count=2 |
    | ${subscription}= | Generate Coffee Subscription | plan="Monthly" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ORIGINS = ["Ethiopia", "Colombia", "Brazil", "Kenya", "Yemen", "Rwanda", "Guatemala", "Costa Rica", "Indonesia", "Peru", "Honduras", "Tanzania"]
    PROCESSES = ["Washed", "Natural", "Honey", "Anaerobic", "Wet Hulled", "Carbonic Maceration", "Experimental"]
    ROAST_LEVELS = ["Light", "Medium", "Medium-Dark", "Dark", "Omni"]
    BREW_METHODS = ["Espresso", "V60", "Chemex", "AeroPress", "French Press", "Moka Pot", "Cold Brew", "Siphon", "Turkish"]
    FLAVOR_NOTES = ["Jasmine", "Blueberry", "Citrus", "Chocolate", "Caramel", "Hazelnut", "Peach", "Honey", "Floral", "Spice", "Brown Sugar", "Blackberry", "Coconut", "Smoky"]
    DRINKS = [
        ("Espresso", 12), ("Americano", 14), ("Latte", 18), ("Cappuccino", 18), ("Flat White", 18),
        ("Mocha", 21), ("Cold Brew", 20), ("V60 Pour Over", 24), ("Spanish Latte", 22), ("Turkish Coffee", 15),
        ("Matcha Latte", 23), ("Croissant", 14), ("Cheesecake", 26), ("Cookie", 9), ("Turkey Sandwich", 28),
    ]
    SUBSCRIPTION_PLANS = {"Weekly": (89, 1), "Bi-Weekly": (119, 1), "Monthly": (149, 2), "Premium Monthly": (229, 3), "Enterprise": (899, 12)}
    GRIND_OPTIONS = ["Whole Bean", "Espresso", "Filter", "French Press", "Moka", "Turkish", "Cold Brew"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    BARISTA_LEVELS = ["Trainee", "Junior Barista", "Senior Barista", "Head Barista", "Roaster", "Coffee Trainer"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        first = random.choice(["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"])
        last = random.choice(["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari"])
        return f"{first} {last}"

    @keyword("Get Coffee Origins")
    def get_coffee_origins(self):
        """Returns supported coffee origin countries.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Coffee Origins |
        """
        return list(self.ORIGINS)

    @keyword("Get Brew Methods")
    def get_brew_methods(self):
        """Returns supported coffee brew methods.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Brew Methods |
        """
        return list(self.BREW_METHODS)

    @keyword("Generate Coffee Bean")
    def generate_coffee_bean(self, origin=None, process=None, roast_level=None, weight_kg=None, price_per_kg=None):
        """Generates a coffee bean lot with origin, process, roast, notes and stock.

        Arguments:
        - ``origin`` (default ``None``): Optional origin value; the default or a generated value is used when omitted.
        - ``process`` (default ``None``): Optional process value; the default or a generated value is used when omitted.
        - ``roast_level`` (default ``None``): Optional roast level value; the default or a generated value is used when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``price_per_kg`` (default ``None``): Optional price per kg value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``bean_id``, ``bean_code``, ``name``, ``origin_country``, ``region``, ``farm``, ``altitude_m``, ``variety``, ``process``, ``roast_level``, ``roast_date``, ``days_since_roast``, ``harvest_year``, ``cupping_score``, ``specialty_grade``, ``flavor_notes``, ``acidity``, ``body``, ``sweetness``, ``weight_kg``, ``remaining_kg``, ``price_per_kg``, ``total_value``, ``currency``, ``supplier``, ``status``.

        Example:
        | ${result}= | Generate Coffee Bean |
        """
        origin = origin or random.choice(self.ORIGINS)
        if origin not in self.ORIGINS:
            raise ValueError(f"Unsupported origin '{origin}'")
        process = process or random.choice(self.PROCESSES)
        roast = roast_level or random.choice(self.ROAST_LEVELS)
        if roast not in self.ROAST_LEVELS:
            roast = "Medium"
        weight = round(float(weight_kg), 2) if weight_kg is not None else random.choice([1, 5, 10, 20, 30, 60])
        price = round(float(price_per_kg), 2) if price_per_kg is not None else round(random.uniform(45, 260), 2)
        roast_date = date.today() - timedelta(days=random.randint(0, 45))
        score = round(random.uniform(78.0, 93.5), 1)
        return {
            "bean_id": f"bean_{secrets.token_hex(4)}",
            "bean_code": f"CB-{random.randint(10000, 99999)}",
            "name": f"{origin} {process} {roast} Roast",
            "origin_country": origin,
            "region": random.choice(["Yirgacheffe", "Sidamo", "Huila", "Antioquia", "Nariño", "Cerrado", "Nyeri", "Haraz", "Bensa", "Tarrazu"]),
            "farm": f"{random.choice(['Gedeb', 'Konga', 'La Esperanza', 'Finca', 'Mount', 'Valley'])} Estate",
            "altitude_m": f"{random.randint(1400, 2200)}-{random.randint(2201, 2800)}",
            "variety": random.choice(["Heirloom", "Bourbon", "Typica", "Caturra", "Geisha", "SL28", "Pacamara", "Catimor"]),
            "process": process,
            "roast_level": roast,
            "roast_date": roast_date.isoformat(),
            "days_since_roast": (date.today() - roast_date).days,
            "harvest_year": date.today().year - random.choice([0, 1]),
            "cupping_score": score,
            "specialty_grade": score >= 80,
            "flavor_notes": random.sample(self.FLAVOR_NOTES, k=random.randint(2, 4)),
            "acidity": random.randint(1, 10),
            "body": random.randint(1, 10),
            "sweetness": random.randint(1, 10),
            "weight_kg": weight,
            "remaining_kg": round(weight * random.uniform(0, 1), 2),
            "price_per_kg": price,
            "total_value": round(weight * price, 2),
            "currency": "SAR",
            "supplier": random.choice(["Saudi Coffee Roasters", "Direct Trade Imports", "Gulf Coffee Merchants", "Local Roastery"]),
            "status": random.choice(["available", "available", "available", "roasted", "reserved", "sold_out", "expired"]),
        }

    @keyword("Generate Roast Profile")
    def generate_roast_profile(self, bean=None, roast_level=None, batch_kg=None, roaster_name=None):
        """Generates a coffee roast profile with temperatures, timings and weight loss.

        Arguments:
        - ``bean`` (default ``None``): Optional bean value; the default or a generated value is used when omitted.
        - ``roast_level`` (default ``None``): Optional roast level value; the default or a generated value is used when omitted.
        - ``batch_kg`` (default ``None``): Optional batch kg value; the default or a generated value is used when omitted.
        - ``roaster_name`` (default ``None``): Optional roaster name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``profile_id``, ``profile_code``, ``bean_id``, ``bean_name``, ``origin_country``, ``roast_level``, ``roast_degree``, ``batch_size_kg``, ``charge_temperature_c``, ``turnaround_temperature_c``, ``drop_temperature_c``, ``first_crack_seconds``, ``development_seconds``, ``total_time_seconds``, ``development_time_ratio``, ``weight_loss_percent``, ``roasted_weight_kg``, ``airflow_percent``, ``heat_percent``, ``roaster_machine``, ``roaster_name``, ``roast_datetime``, ``cupping_result``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Roast Profile |
        """
        bean = bean or self.generate_coffee_bean()
        roast_level = roast_level or bean.get("roast_level", random.choice(self.ROAST_LEVELS))
        batch = float(batch_kg) if batch_kg is not None else random.choice([1, 2, 5, 10, 12, 20, 30])
        total_seconds = random.randint(480, 840)
        first_crack = random.randint(360, 540)
        charge_temp = random.randint(180, 220)
        drop_temp = {"Light": random.randint(195, 205), "Medium": random.randint(205, 215), "Medium-Dark": random.randint(215, 225), "Dark": random.randint(225, 240), "Omni": random.randint(208, 220)}.get(roast_level, 212)
        loss_percent = round(random.uniform(12.0, 22.0), 1)
        return {
            "profile_id": f"rst_{secrets.token_hex(4)}",
            "profile_code": f"RP-{random.randint(1000, 9999)}",
            "bean_id": bean.get("bean_id"),
            "bean_name": bean.get("name"),
            "origin_country": bean.get("origin_country"),
            "roast_level": roast_level,
            "roast_degree": random.choice(["Cinnamon", "City", "City+", "Full City", "Full City+", "Vienna", "French"]),
            "batch_size_kg": batch,
            "charge_temperature_c": charge_temp,
            "turnaround_temperature_c": random.randint(85, 105),
            "drop_temperature_c": drop_temp,
            "first_crack_seconds": first_crack,
            "development_seconds": total_seconds - first_crack,
            "total_time_seconds": total_seconds,
            "development_time_ratio": round((total_seconds - first_crack) * 100.0 / total_seconds, 1),
            "weight_loss_percent": loss_percent,
            "roasted_weight_kg": round(batch * (1 - loss_percent / 100.0), 2),
            "airflow_percent": random.randint(30, 100),
            "heat_percent": random.randint(40, 100),
            "roaster_machine": random.choice(["Giesen W6A", "Probat P12", "Loring S15", "Diedrich IR-12", "Mill City 10kg"]),
            "roaster_name": roaster_name or self._person(),
            "roast_datetime": self._iso(self._now() - timedelta(days=random.randint(0, 15), hours=random.randint(1, 8))),
            "cupping_result": random.choice(["excellent", "good", "good", "developed", "baked", "underdeveloped", "scorched"]),
            "status": random.choice(["completed", "completed", "completed", "sample", "failed"]),
            "notes": random.choice(["", "Increase development time slightly", "Great sweetness", "Watch first crack timing", "Profile for espresso"]),
        }

    @keyword("Generate Brew Recipe")
    def generate_brew_recipe(self, method=None, coffee_g=None, water_ml=None, water_temp_c=None, barista_name=None):
        """Generates a coffee brew recipe with ratio, grind, temperature, time and yield.

        Arguments:
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.
        - ``coffee_g`` (default ``None``): Optional coffee g value; the default or a generated value is used when omitted.
        - ``water_ml`` (default ``None``): Optional water ml value; the default or a generated value is used when omitted.
        - ``water_temp_c`` (default ``None``): Optional water temp c value; the default or a generated value is used when omitted.
        - ``barista_name`` (default ``None``): Optional barista name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``recipe_id``, ``recipe_code``, ``name``, ``method``, ``coffee_dose_g``, ``water_ml``, ``brew_ratio``, ``water_temperature_c``, ``grind_size``, ``brew_time_seconds``, ``yield_ml``, ``pressure_bar``, ``bloom_seconds``, ``ice_g``, ``steps``, ``bean_id``, ``machine``, ``barista_name``, ``tasting_notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Brew Recipe |
        """
        method = method or random.choice(self.BREW_METHODS)
        if method not in self.BREW_METHODS:
            raise ValueError(f"Unsupported brew method '{method}'")
        defaults = {"Espresso": (18, 36, 93, 28, "Fine"), "V60": (15, 250, 93, 180, "Medium-Fine"), "Chemex": (30, 500, 94, 240, "Medium-Coarse"), "AeroPress": (15, 230, 85, 120, "Medium-Fine"), "French Press": (30, 500, 94, 240, "Coarse"), "Moka Pot": (16, 180, 95, 180, "Fine"), "Cold Brew": (100, 1000, 20, 43200, "Coarse"), "Siphon": (20, 300, 92, 150, "Medium"), "Turkish": (10, 100, 90, 180, "Extra Fine")}
        default_coffee, default_water, default_temp, default_time, default_grind = defaults.get(method, (18, 300, 93, 180, "Medium"))
        coffee = float(coffee_g) if coffee_g is not None else default_coffee
        water = float(water_ml) if water_ml is not None else default_water
        temp = float(water_temp_c) if water_temp_c is not None else default_temp
        return {
            "recipe_id": f"brw_{secrets.token_hex(4)}",
            "recipe_code": f"BR-{random.randint(1000, 9999)}",
            "name": f"{method} {random.choice(['Classic', 'Signature', 'House', 'Single Origin', 'Competition', 'Iced'])} Recipe",
            "method": method,
            "coffee_dose_g": coffee,
            "water_ml": water,
            "brew_ratio": f"1:{round(water / coffee, 1)}",
            "water_temperature_c": temp,
            "grind_size": default_grind,
            "brew_time_seconds": default_time,
            "yield_ml": round(water * random.uniform(0.75, 0.92), 1) if method not in ("Espresso", "Cold Brew", "Turkish") else (round(water, 1) if method != "Cold Brew" else round(water * 0.85, 1)),
            "pressure_bar": round(random.uniform(8.5, 9.5), 1) if method == "Espresso" else None,
            "bloom_seconds": random.choice([30, 45]) if method in ("V60", "Chemex", "AeroPress") else None,
            "ice_g": random.randint(80, 150) if random.choice([False, False, True]) else 0,
            "steps": random.sample(["Bloom", "First pour", "Second pour", "Stir", "Steep", "Press", "Draw down", "Serve"], k=min(4, random.randint(2, 4))),
            "bean_id": f"bean_{secrets.token_hex(3)}",
            "machine": random.choice(["La Marzocco Linea", "Victoria Arduino", "Mazzer grinder", "Fellow Stagg", "Hario V60", "Cafe hand grinder"]),
            "barista_name": barista_name or self._person(),
            "tasting_notes": random.sample(self.FLAVOR_NOTES, k=random.randint(2, 4)),
            "status": random.choice(["draft", "active", "active", "seasonal", "archived"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 200))),
        }

    @keyword("Generate Cafe Order")
    def generate_cafe_order(self, customer_name=None, items_count=None, order_type=None, status=None, barista_name=None):
        """Generates a cafe order with drink/food items, VAT and pickup details.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``order_type`` (default ``None``): Optional order type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``barista_name`` (default ``None``): Optional barista name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``customer_name``, ``customer_phone``, ``order_type``, ``items``, ``items_count``, ``total_quantity``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``barista_name``, ``loyalty_points_earned``, ``order_time``, ``estimated_ready_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cafe Order |
        """
        order_type = order_type or random.choice(["Dine In", "Takeaway", "Delivery", "Pickup", "Drive Thru"])
        count = int(items_count) if items_count is not None else random.randint(1, 5)
        lines = []
        subtotal = 0.0
        for _ in range(count):
            name, base_price = random.choice(self.DRINKS)
            qty = random.randint(1, 3)
            size = random.choice(["Small", "Medium", "Large"]) if not name[0].isupper() or True else "Regular"
            size_add = {"Small": -2, "Medium": 0, "Large": 4}.get(size, 0)
            price = round(max(5, base_price + size_add), 2)
            line = round(price * qty, 2)
            subtotal += line
            lines.append({"item_name": name, "size": size, "quantity": qty, "unit_price": price, "line_total": line, "milk": random.choice(["Regular", "Skim", "Oat", "Almond", "None"]), "extras": random.sample(["Extra shot", "Vanilla syrup", "Caramel", "Cinnamon", "Sugar-free syrup"], k=random.randint(0, 2))})
        subtotal = round(subtotal, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.0, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        now = self._now()
        return {
            "order_id": f"co_{secrets.token_hex(5)}",
            "order_number": f"CF-{now.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "order_type": order_type,
            "items": lines,
            "items_count": len(lines),
            "total_quantity": sum(line["quantity"] for line in lines),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Loyalty Points"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending"]),
            "barista_name": barista_name or self._person(),
            "loyalty_points_earned": int((subtotal - discount) // 2),
            "order_time": self._iso(now),
            "estimated_ready_at": self._iso(now + timedelta(minutes=random.randint(2, 15))),
            "status": status or random.choice(["new", "preparing", "preparing", "ready", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "No sugar", "Extra hot", "Name on cup: Ahmed", "Rush order"]),
        }

    @keyword("Generate Barista")
    def generate_barista(self, name=None, level=None, specialty=None, status=None):
        """Generates a barista profile with level, certifications, schedule and rating.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``barista_id``, ``employee_number``, ``name``, ``level``, ``specialty``, ``years_experience``, ``certifications``, ``rating``, ``latte_art_skill``, ``cupping_score_avg``, ``shift``, ``work_days``, ``hourly_rate``, ``phone``, ``email``, ``hire_date``, ``favorite_drink``, ``status``.

        Example:
        | ${result}= | Generate Barista |
        """
        level = level or random.choice(self.BARISTA_LEVELS)
        if level not in self.BARISTA_LEVELS:
            level = "Barista"
        years = random.randint(0, 15)
        return {
            "barista_id": f"bar_{secrets.token_hex(4)}",
            "employee_number": f"EMP-{random.randint(1000, 9999)}",
            "name": name or self._person(),
            "level": level,
            "specialty": specialty or random.choice(["Espresso", "Filter Brew", "Latte Art", "Roasting", "Cupping", "Customer Experience"]),
            "years_experience": years,
            "certifications": random.sample(["SCA Barista Skills", "SCA Brewing", "SCA Roasting", "Latte Art Certified", "First Aid", "Food Safety"], k=random.randint(1, 3)),
            "rating": round(random.uniform(3.8, 5.0), 1),
            "latte_art_skill": random.randint(1, 10),
            "cupping_score_avg": round(random.uniform(78, 92), 1) if "Roasting" in level or "Roaster" in level else None,
            "shift": random.choice(["Morning", "Evening", "Night", "Rotating"]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "hourly_rate": round(random.uniform(20, 65), 2),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"barista_{secrets.token_hex(3)}@example.sa",
            "hire_date": (date.today() - timedelta(days=random.randint(30, 1500))).isoformat(),
            "favorite_drink": random.choice(["Flat White", "V60", "Spanish Latte", "Espresso", "Cold Brew", "Turkish Coffee"]),
            "status": status or random.choice(["active", "active", "active", "on_leave", "training", "inactive"]),
        }

    @keyword("Generate Coffee Subscription")
    def generate_coffee_subscription(self, customer_name=None, plan=None, frequency=None, roast_level=None, grind=None, status=None):
        """Generates a coffee bean subscription with plan, frequency, price and next shipment.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``frequency`` (default ``None``): Optional frequency value; the default or a generated value is used when omitted.
        - ``roast_level`` (default ``None``): Optional roast level value; the default or a generated value is used when omitted.
        - ``grind`` (default ``None``): Optional grind value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``customer_name``, ``customer_phone``, ``city``, ``plan``, ``frequency``, ``bag_count``, ``bag_size_g``, ``roast_level``, ``preferred_origins``, ``grind_option``, ``flavor_preference``, ``price``, ``currency``, ``start_date``, ``next_shipment_date``, ``days_until_next_shipment``, ``auto_renew``, ``delivery_method``, ``payment_method``, ``shipments_completed``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coffee Subscription |
        """
        plan = plan or random.choice(list(self.SUBSCRIPTION_PLANS.keys()))
        if plan not in self.SUBSCRIPTION_PLANS:
            plan = "Monthly"
        price, bags = self.SUBSCRIPTION_PLANS[plan]
        frequency = frequency or ("Weekly" if plan == "Weekly" else "Bi-Weekly" if plan == "Bi-Weekly" else "Monthly")
        roast = roast_level or random.choice(self.ROAST_LEVELS)
        grind = grind or random.choice(self.GRIND_OPTIONS)
        start = date.today() - timedelta(days=random.randint(0, 90))
        next_ship = date.today() + timedelta(days=random.choice([1, 2, 3, 5, 7, 14]))
        return {
            "subscription_id": f"csub_{secrets.token_hex(4)}",
            "subscription_number": f"CS-{random.randint(100000, 999999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": random.choice(self.CITIES),
            "plan": plan,
            "frequency": frequency,
            "bag_count": bags,
            "bag_size_g": random.choice([250, 500, 1000]),
            "roast_level": roast,
            "preferred_origins": random.sample(self.ORIGINS, k=random.randint(1, 3)),
            "grind_option": grind,
            "flavor_preference": random.sample(self.FLAVOR_NOTES, k=random.randint(1, 3)),
            "price": float(price),
            "currency": "SAR",
            "start_date": start.isoformat(),
            "next_shipment_date": next_ship.isoformat(),
            "days_until_next_shipment": (next_ship - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "delivery_method": random.choice(["Home delivery", "Pickup from cafe", "Courier"]),
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Credit Card"]),
            "shipments_completed": random.randint(0, 24),
            "status": status or random.choice(["active", "active", "active", "paused", "cancelled", "expired"]),
            "notes": random.choice(["", "Leave at door", "Grind for V60", "No dark roasts", "Gift subscription"]),
        }

    @keyword("Generate Coffee Cupping Session")
    def generate_coffee_cupping_session(self, host_name=None, beans=None, session_date=None, status=None):
        """Generates a coffee cupping session with bean scores and flavor notes.

        Arguments:
        - ``host_name`` (default ``None``): Optional host name override; a realistic value is chosen when omitted.
        - ``beans`` (default ``None``): Optional beans value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``cupping_id``, ``session_number``, ``host_name``, ``session_date``, ``start_time``, ``location``, ``beans``, ``beans_count``, ``results``, ``top_bean``, ``participants``, ``blind_session``, ``score_sheet_standard``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coffee Cupping Session |
        """
        host_name = host_name or self._person()
        if beans:
            bean_list = list(beans)
        else:
            bean_list = [self.generate_coffee_bean() for _ in range(random.randint(2, 6))]
        day = date.fromisoformat(str(session_date)[:10]) if session_date else date.today() + timedelta(days=random.choice([-7, 0, 1, 3, 7, 14]))
        results = []
        for bean in bean_list:
            scores = {
                "fragrance": random.randint(6, 10), "flavor": random.randint(6, 10), "acidity": random.randint(5, 10),
                "body": random.randint(5, 10), "balance": random.randint(6, 10), "aftertaste": random.randint(6, 10), "clean_cup": random.randint(7, 10),
            }
            overall = round(sum(scores.values()) / len(scores) * 10 - random.uniform(1.5, 5.5), 1)
            results.append({"bean_id": bean.get("bean_id"), "bean_name": bean.get("name"), "origin": bean.get("origin_country"), "scores": scores, "overall_score": min(98.0, max(70.0, overall)), "flavor_notes": random.sample(self.FLAVOR_NOTES, k=3), "defects": random.choice([0, 0, 0, 1, 2]), "rank": 0})
        results.sort(key=lambda item: item["overall_score"], reverse=True)
        for index, item in enumerate(results):
            item["rank"] = index + 1
        return {
            "cupping_id": f"cup_{secrets.token_hex(4)}",
            "session_number": f"CUP-{day.year}-{random.randint(100, 999)}",
            "host_name": host_name,
            "session_date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "14:00", "16:00"]),
            "location": random.choice(["Roastery Lab", "Cafe Training Room", "Cupping Room", "Trade Show Booth"]),
            "beans": bean_list,
            "beans_count": len(bean_list),
            "results": results,
            "top_bean": results[0]["bean_name"] if results else None,
            "participants": random.sample(["Head Roaster", "Quality Manager", "Green Buyer", "Barista Team", "Guest Judge"], k=random.randint(2, 5)),
            "blind_session": random.choice([True, True, False]),
            "score_sheet_standard": random.choice(["SCA Cupping Form", "CQI Form", "Internal Form"]),
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Great lineup this month", "Rank top 2 for new menu", "Check moisture content", "Record for traceability"]),
        }
