import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MealPrepDataGenerator:
    """
    Robot Framework library for meal-prep test data: kitchens, chefs, menu
    items, customers, orders, weekly subscriptions, deliveries, suppliers,
    production batches and invoices.

    Generators are dynamic, derive macros margins, subscription totals,
    delivery fees, batch yields and invoice totals from linked records and accept
    optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${kitchen}= | Generate Meal Prep Kitchen | city=Riyadh |
    | ${item}= | Generate Meal Prep Menu Item | meal_type=Lunch |
    | ${order}= | Generate Meal Prep Order | quantity=5 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PLAN_TYPES = ["Weight Loss", "Muscle Gain", "Balanced", "Keto", "Low Carb", "High Protein", "Vegetarian", "Vegan", "Family Plan", "Athlete Performance"]
    DIETARY_PREFERENCES = ["Standard", "Vegetarian", "Vegan", "Gluten-Free", "Dairy-Free", "Low Carb", "Keto", "Halal", "High Protein", "Low Sodium"]
    MEAL_TYPES = ["Breakfast", "Lunch", "Dinner", "Snack", "Dessert", "Beverage"]
    ALLERGENS = ["Gluten", "Dairy", "Eggs", "Nuts", "Soy", "Fish", "Shellfish", "Sesame"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    KITCHEN_NAMES = ["Fit Kitchen", "Macro Meal Prep", "Fresh Prep Co", "Al Noor Meal Prep", "Lean Kitchen", "Green Meal Box", "Daily Macros", "Smart Prep"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(MealPrepDataGenerator.FIRST_NAMES)} {random.choice(MealPrepDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 14)))

    @keyword("Get Meal Prep Plan Types")
    def get_meal_prep_plan_types(self):
        """Returns supported meal-prep plan types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Meal Prep Plan Types |
        """
        return list(self.PLAN_TYPES)

    @keyword("Get Meal Prep Dietary Preferences")
    def get_meal_prep_dietary_preferences(self):
        """Returns supported meal-prep dietary preferences.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Meal Prep Dietary Preferences |
        """
        return list(self.DIETARY_PREFERENCES)

    @keyword("Generate Meal Prep Kitchen")
    def generate_meal_prep_kitchen(self, name=None, city=None, status=None, overrides=None):
        """Generates a meal-prep kitchen with capacity, plans, equipment, certifications, fleet and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``kitchen_id``, ``kitchen_code``, ``name``, ``head_chef``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``capacity_meals_daily``, ``menu_items_count``, ``plan_types``, ``dietary_preferences``, ``kitchen_areas``, ``cold_storage_units``, ``blast_chillers``, ``packaging_type``, ``macro_labeling``, ``haccp``, ``iso_22000``, ``halal_certified``, ``subscription_service``, ``corporate_orders``, ``gym_partnerships``, ``delivery_fleet``, ``delivery_radius_km``, ``delivery_windows``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meal Prep Kitchen |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.KITCHEN_NAMES)} {city}"
        record = {
            "kitchen_id": f"mpk_{secrets.token_hex(4)}",
            "kitchen_code": f"MPK-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "head_chef": self._person(),
            "operations_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Industrial Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"orders_{secrets.token_hex(3)}@mealprep.example.sa",
            "website": f"https://www.mealprep_{secrets.token_hex(2)}.example.sa",
            "capacity_meals_daily": random.randint(300, 8000),
            "menu_items_count": random.randint(20, 220),
            "plan_types": random.sample(self.PLAN_TYPES, k=random.randint(4, 8)),
            "dietary_preferences": random.sample(self.DIETARY_PREFERENCES, k=random.randint(5, 9)),
            "kitchen_areas": random.sample(["Hot Kitchen", "Cold Kitchen", "Bakery", "Juicing", "Packing", "Blast Chilling", "Dishwashing", "Dispatch"], k=random.randint(4, 7)),
            "cold_storage_units": random.randint(2, 18),
            "blast_chillers": random.randint(1, 8),
            "packaging_type": random.choice(["Sealed trays", "Vacuum bags", "Compostable boxes", "Glass containers", "Mixed packaging"]),
            "macro_labeling": random.choice([True, True, True]),
            "haccp": random.choice([True, True, False]),
            "iso_22000": random.choice([True, True, False]),
            "halal_certified": True,
            "subscription_service": random.choice([True, True, True]),
            "corporate_orders": random.choice([True, True, False]),
            "gym_partnerships": random.choice([True, True, False]),
            "delivery_fleet": random.choice([True, True, False]),
            "delivery_radius_km": random.randint(5, 80),
            "delivery_windows": random.sample(["06:00-08:00", "07:00-09:00", "11:00-13:00", "16:00-18:00", "18:00-20:00"], k=random.randint(2, 4)),
            "opening_hours": random.choice(["05:00-23:00", "06:00-22:00", "07:00-21:00", "24 hours"]),
            "staff_count": random.randint(8, 150),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1800),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "packing", "maintenance", "closed"]),
            "notes": random.choice(["", "Macro-labeled meals", "HACCP certified", "Gym partnerships", "Compostable packaging"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meal Prep Chef")
    def generate_meal_prep_chef(self, kitchen=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a meal-prep chef with specialty, certifications, shift, capacity, hourly rate and status.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``chef_id``, ``chef_code``, ``kitchen_id``, ``kitchen_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``shift``, ``meals_per_hour``, ``hourly_rate``, ``rating``, ``kitchen``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meal Prep Chef |
        """
        kitchen = kitchen or self.generate_meal_prep_kitchen()
        name = name or self._person()
        record = {
            "chef_id": f"mpc_{secrets.token_hex(4)}",
            "chef_code": f"CHEF-{random.randint(10000, 99999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "kitchen_name": kitchen.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@chef.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["High Protein", "Low Carb", "Vegan", "Keto", "Grilling", "Batch Cooking", "Sauces", "Breakfast", "Desserts", "Sports Nutrition"]),
            "certifications": random.sample(["Food Safety Level 1", "Food Safety Level 2", "HACCP", "Culinary Diploma", "Sports Nutrition", "First Aid"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 26),
            "languages": random.sample(["Arabic", "English", "French", "Hindi", "Tagalog"], k=random.randint(1, 3)),
            "shift": random.choice(["Early Morning", "Morning", "Afternoon", "Night", "Rotating"]),
            "meals_per_hour": random.randint(20, 150),
            "hourly_rate": round(random.uniform(60, 240), 2),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "kitchen": kitchen,
            "currency": kitchen.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_shift", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "High-volume specialist", "Sauce expert", "Sports nutrition", "Breakfast specialist"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meal Prep Menu Item")
    def generate_meal_prep_menu_item(self, kitchen=None, name=None, meal_type=None, size=None, price=None, calories=None, protein_g=None, overrides=None):
        """Generates a menu item with macros, ingredients, allergens, dietary tags, cost, margin and price.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``meal_type`` (default ``None``): Optional meal type override; a realistic value is chosen when omitted.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``calories`` (default ``None``): Optional calories value; the default or a generated value is used when omitted.
        - ``protein_g`` (default ``None``): Optional protein g value; the default or a generated value is used when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``menu_item_id``, ``sku``, ``kitchen_id``, ``kitchen_name``, ``name``, ``meal_type``, ``size``, ``calories``, ``protein_g``, ``carbs_g``, ``fat_g``, ``protein_calories_percent``, ``ingredients``, ``allergens``, ``dietary_tags``, ``unit_price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``shelf_life_days``, ``prep_minutes``, ``reheatable``, ``available``, ``monthly_orders``, ``kitchen``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meal Prep Menu Item |
        """
        kitchen = kitchen or self.generate_meal_prep_kitchen()
        meal_type = meal_type or random.choice(self.MEAL_TYPES)
        size = size or random.choice(["Regular", "Regular", "Large", "Family", "Snack"])
        name = name or f"{random.choice(['Grilled Chicken', 'Beef Bowl', 'Salmon Plate', 'Chickpea Curry', 'Turkey Wrap', 'Egg White Box', 'Quinoa Salad', 'Protein Pasta'])} {meal_type}"
        cals = int(calories) if calories is not None else random.randint(220, 850)
        protein = float(protein_g) if protein_g is not None else round(random.uniform(15, 55), 1)
        carbs = round(random.uniform(15, 80), 1)
        fat = round(random.uniform(5, 35), 1)
        computed = round(18 + cals * 0.045 + protein * 0.9, 2)
        if size in ("Large", "Family"):
            computed = round(computed * (1.3 if size == "Large" else 1.8), 2)
        unit_price = float(price) if price is not None else computed
        cost = round(unit_price * random.uniform(0.42, 0.65), 2)
        tags = []
        if protein >= 35:
            tags.append("High Protein")
        if cals <= 420:
            tags.append("Low Calorie")
        if carbs <= 25:
            tags.append("Low Carb")
        if random.choice([False, False, True]):
            tags.append("Vegan")
        if random.choice([False, True]):
            tags.append("Gluten-Free")
        record = {
            "menu_item_id": f"mpi_{secrets.token_hex(4)}",
            "sku": f"MP-{random.randint(10000, 99999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "kitchen_name": kitchen.get("name"),
            "name": name,
            "meal_type": meal_type,
            "size": size,
            "calories": cals,
            "protein_g": protein,
            "carbs_g": carbs,
            "fat_g": fat,
            "protein_calories_percent": round(protein * 4 / max(1, cals) * 100.0, 1),
            "ingredients": random.sample(["Chicken breast", "Lean beef", "Salmon", "Eggs", "Quinoa", "Brown rice", "Sweet potato", "Broccoli", "Spinach", "Chickpeas", "Avocado", "Olive oil", "Greek yogurt"], k=random.randint(4, 8)),
            "allergens": random.sample(self.ALLERGENS, k=random.randint(0, 3)),
            "dietary_tags": tags,
            "unit_price": unit_price,
            "cost_price": cost,
            "margin_amount": round(unit_price - cost, 2),
            "margin_percent": round((unit_price - cost) / unit_price * 100.0, 1) if unit_price else 0.0,
            "shelf_life_days": random.choice([2, 3, 4, 5, 7]),
            "prep_minutes": random.randint(10, 45),
            "reheatable": random.choice([True, True, False]),
            "available": random.choice([True, True, True, False]),
            "monthly_orders": random.randint(10, 3000),
            "kitchen": kitchen,
            "currency": kitchen.get("currency", "SAR"),
            "status": random.choice(["available", "available", "available", "limited", "seasonal", "sold_out", "discontinued"]),
            "notes": random.choice(["", "Best seller", "Chef special", "Macro labeled", "New recipe"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meal Prep Customer")
    def generate_meal_prep_customer(self, kitchen=None, name=None, customer_type=None, plan_type=None, status=None, overrides=None):
        """Generates a customer with type, plan, dietary preferences, allergies, delivery preferences and spend.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``plan_type`` (default ``None``): Optional service plan type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``kitchen_id``, ``name``, ``email``, ``phone``, ``customer_type``, ``city``, ``district``, ``address``, ``plan_type``, ``dietary_preferences``, ``allergies``, ``meals_per_week``, ``target_calories``, ``delivery_window``, ``delivery_notes``, ``subscription_active``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``gym_name``, ``kitchen``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meal Prep Customer |
        """
        kitchen = kitchen or self.generate_meal_prep_kitchen()
        name = name or self._person()
        record = {
            "customer_id": f"mpcu_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "customer_type": customer_type or random.choice(["Individual", "Individual", "Family", "Corporate", "Gym", "Athlete"]),
            "city": kitchen.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'North Street'])}",
            "plan_type": plan_type or random.choice(kitchen.get("plan_types", self.PLAN_TYPES)),
            "dietary_preferences": random.sample(kitchen.get("dietary_preferences", self.DIETARY_PREFERENCES), k=min(len(kitchen.get("dietary_preferences", self.DIETARY_PREFERENCES)), random.randint(1, 3))),
            "allergies": random.sample(self.ALLERGENS, k=random.randint(0, 2)),
            "meals_per_week": random.choice([5, 10, 12, 15, 20, 25]),
            "target_calories": random.choice([1400, 1600, 1800, 2000, 2200, 2500, 3000]),
            "delivery_window": random.choice(["06:00-08:00", "07:00-09:00", "11:00-13:00", "16:00-18:00", "18:00-20:00"]),
            "delivery_notes": random.choice(["", "Call on arrival", "Leave at reception", "Ring bell", "Gate code 1234"]),
            "subscription_active": random.choice([True, True, False]),
            "orders_count": random.randint(1, 260),
            "lifetime_spend": round(random.uniform(80, 18000), 2),
            "loyalty_points": random.randint(0, 1800),
            "gym_name": random.choice([None, None, "Iron House Gym", "Fitness Time", "PureGym", "Sports Club"]),
            "kitchen": kitchen,
            "currency": kitchen.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "new", "paused", "vip", "inactive"]),
            "notes": random.choice(["", "No nuts", "Prefers early delivery", "Corporate account", "High-protein focus"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meal Prep Order")
    def generate_meal_prep_order(self, kitchen=None, menu_item=None, customer=None, quantity=None, size=None, order_date=None, status=None, overrides=None):
        """Generates a meal order with size, quantity, unit price, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``menu_item`` (default ``None``): Optional menu item value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``kitchen_id``, ``kitchen_name``, ``customer_id``, ``customer_name``, ``menu_item_id``, ``menu_item_name``, ``meal_type``, ``size``, ``quantity``, ``unit_price``, ``calories_total``, ``protein_total_g``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``delivery_date``, ``delivery_window``, ``payment_method``, ``paid``, ``cutlery``, ``notes``, ``kitchen``, ``menu_item``, ``customer``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Meal Prep Order |
        """
        kitchen = kitchen or self.generate_meal_prep_kitchen()
        menu_item = menu_item or self.generate_meal_prep_menu_item(kitchen=kitchen)
        customer = customer or self.generate_meal_prep_customer(kitchen=kitchen)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        qty = int(quantity) if quantity is not None else random.randint(1, 10)
        chosen_size = size or menu_item.get("size", "Regular")
        base = float(menu_item.get("unit_price", 45.0))
        factor = {"Regular": 1.0, "Large": 1.3, "Family": 1.8, "Snack": 0.65}.get(chosen_size, 1.0)
        unit = round(base * factor, 2)
        subtotal = round(unit * qty, 2)
        discount_pct = 10 if qty >= 8 else (5 if qty >= 5 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        delivery = round(random.choice([0, 15, 20, 25, 30]), 2)
        vat = round((subtotal - discount + delivery) * 0.15, 2)
        record = {
            "order_id": f"mpo_{secrets.token_hex(4)}",
            "order_number": f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "kitchen_name": kitchen.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "menu_item_id": menu_item.get("menu_item_id"),
            "menu_item_name": menu_item.get("name"),
            "meal_type": menu_item.get("meal_type"),
            "size": chosen_size,
            "quantity": qty,
            "unit_price": unit,
            "calories_total": int(menu_item.get("calories", 400) or 400) * qty,
            "protein_total_g": round(float(menu_item.get("protein_g", 25) or 25) * qty, 1),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "delivery_fee": delivery,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + delivery + vat, 2),
            "order_date": day.isoformat(),
            "delivery_date": (day + timedelta(days=random.choice([0, 1, 1, 2]))).isoformat(),
            "delivery_window": customer.get("delivery_window", "07:00-09:00"),
            "payment_method": random.choice(["Card", "Apple Pay", "Online", "Bank Transfer"]),
            "paid": random.choice([True, True, False]),
            "cutlery": random.choice([True, False]),
            "notes": random.choice(["", "No sauce", "Extra protein", "Leave at reception", "Heating instructions included"]),
            "kitchen": kitchen,
            "menu_item": menu_item,
            "customer": customer,
            "currency": kitchen.get("currency", "SAR"),
            "status": status or random.choice(["placed", "placed", "confirmed", "preparing", "packed", "out_for_delivery", "completed", "completed", "cancelled"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meal Prep Weekly Subscription")
    def generate_meal_prep_weekly_subscription(self, kitchen=None, customer=None, plan_type=None, weeks=None, start_date=None, status=None, overrides=None):
        """Generates a weekly subscription with meals included, delivered/remaining counts, discount, VAT and total.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plan_type`` (default ``None``): Optional service plan type override.
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``kitchen_id``, ``kitchen_name``, ``customer_id``, ``customer_name``, ``plan_type``, ``start_date``, ``end_date``, ``weeks``, ``meals_per_week``, ``meals_included``, ``meals_delivered``, ``meals_remaining``, ``price_per_meal``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``delivery_days``, ``delivery_window``, ``pause_allowed``, ``auto_renew``, ``dietary_notes``, ``kitchen``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meal Prep Weekly Subscription |
        """
        kitchen = kitchen or self.generate_meal_prep_kitchen()
        customer = customer or self.generate_meal_prep_customer(kitchen=kitchen)
        plan_type = plan_type or customer.get("plan_type") or random.choice(kitchen.get("plan_types", self.PLAN_TYPES))
        duration = int(weeks) if weeks is not None else random.choice([2, 4, 8, 12, 16])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        per_week = random.choice([5, 10, 12, 15, 20, 25])
        price_per_meal = round(random.uniform(28, 75), 2)
        meals_included = duration * per_week
        subtotal = round(price_per_meal * meals_included, 2)
        discount_pct = 15 if duration >= 12 else (10 if duration >= 8 else (5 if duration >= 4 else 0))
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "subscription_id": f"mpsub_{secrets.token_hex(4)}",
            "subscription_number": f"SUB-{random.randint(100000, 999999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "kitchen_name": kitchen.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "plan_type": plan_type,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 7)).isoformat(),
            "weeks": duration,
            "meals_per_week": per_week,
            "meals_included": meals_included,
            "meals_delivered": random.randint(0, meals_included),
            "meals_remaining": 0,
            "price_per_meal": price_per_meal,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "delivery_days": random.sample(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], k=random.randint(2, 5)),
            "delivery_window": customer.get("delivery_window", "07:00-09:00"),
            "pause_allowed": random.choice([True, True, False]),
            "auto_renew": random.choice([True, False]),
            "dietary_notes": customer.get("dietary_preferences"),
            "kitchen": kitchen,
            "customer": customer,
            "currency": kitchen.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "paused", "pending", "expired", "cancelled"]),
            "notes": random.choice(["", "No nuts", "Extra sauce on side", "Pause next week", "Auto-renew enabled"]),
        }
        record["meals_remaining"] = max(0, meals_included - int(record["meals_delivered"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meal Prep Delivery")
    def generate_meal_prep_delivery(self, kitchen=None, order=None, subscription=None, driver=None, delivery_date=None, status=None, overrides=None):
        """Generates a delivery with driver, distance, stops, fee, tip, timing and status.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``kitchen_id``, ``order_id``, ``order_number``, ``subscription_id``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``dispatch_time``, ``distance_km``, ``stops_count``, ``vehicle``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``on_time``, ``temperature_ok``, ``contactless``, ``kitchen``, ``order``, ``subscription``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meal Prep Delivery |
        """
        kitchen = kitchen or self.generate_meal_prep_kitchen()
        order = order or self.generate_meal_prep_order(kitchen=kitchen)
        if subscription is None and random.choice([True, False]):
            subscription = self.generate_meal_prep_weekly_subscription(kitchen=kitchen, customer=order.get("customer"))
        driver = driver or self._person()
        day = date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0)
        distance = round(random.uniform(1.5, 22.0), 1)
        fee = float(order.get("delivery_fee", 20.0))
        tip = round(random.choice([0, 5, 10, 15]), 2)
        estimated = random.randint(15, 60)
        actual = max(5, estimated + random.randint(-5, 20))
        record = {
            "delivery_id": f"mpd_{secrets.token_hex(4)}",
            "delivery_code": f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "subscription_id": subscription.get("subscription_id") if subscription else None,
            "customer_id": order.get("customer_id"),
            "customer_name": order.get("customer_name"),
            "driver_name": driver,
            "date": day.isoformat(),
            "dispatch_time": random.choice(["06:05", "07:10", "11:15", "16:20", "18:25"]),
            "distance_km": distance,
            "stops_count": random.randint(1, 8),
            "vehicle": random.choice(["Van", "Car", "Motorbike", "Insulated Van", "Bicycle"]),
            "estimated_minutes": estimated,
            "actual_minutes": actual,
            "delivery_fee": fee,
            "tip": tip,
            "total_collected": round(fee + tip, 2),
            "on_time": actual <= estimated,
            "temperature_ok": random.choice([True, True, True, False]),
            "contactless": random.choice([True, True, False]),
            "kitchen": kitchen,
            "order": order,
            "subscription": subscription,
            "currency": kitchen.get("currency", "SAR"),
            "status": status or random.choice(["assigned", "out_for_delivery", "delivered", "delivered", "delivered", "delayed", "failed", "cancelled"]),
            "notes": random.choice(["", "Left with reception", "Customer called", "Delivered cold", "Gate code needed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meal Prep Supplier")
    def generate_meal_prep_supplier(self, kitchen=None, name=None, category=None, status=None, overrides=None):
        """Generates a supplier with category, products, lead time, payment terms, quality and status.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``supplier_id``, ``supplier_code``, ``kitchen_id``, ``name``, ``contact_person``, ``email``, ``phone``, ``category``, ``products_supplied``, ``city``, ``lead_time_days``, ``minimum_order``, ``payment_terms``, ``delivery_fee``, ``cold_chain``, ``quality_rating``, ``on_time_delivery_percent``, ``contract_expiry``, ``kitchen``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meal Prep Supplier |
        """
        kitchen = kitchen or self.generate_meal_prep_kitchen()
        name = name or random.choice(["Fresh Farm Produce", "Prime Protein Supply", "Gulf Packaging", "Green Valley Vegetables", "Al Noor Dairy", "Healthy Grains Co", "Cold Chain Logistics"])
        record = {
            "supplier_id": f"mps_{secrets.token_hex(4)}",
            "supplier_code": f"SUPP-{random.randint(1000, 9999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "name": name,
            "contact_person": self._person(),
            "email": f"orders_{secrets.token_hex(3)}@supplier.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "category": category or random.choice(["Fresh Produce", "Meat & Poultry", "Seafood", "Dairy & Eggs", "Grains & Legumes", "Healthy Fats", "Packaging", "Supplements", "Cleaning Supplies"]),
            "products_supplied": random.sample(["Chicken breast", "Beef", "Salmon", "Eggs", "Greek yogurt", "Quinoa", "Brown rice", "Broccoli", "Avocado", "Olive oil", "Sealed trays", "Labels"], k=random.randint(2, 5)),
            "city": random.choice(self.CITIES),
            "lead_time_days": random.randint(1, 10),
            "minimum_order": round(random.uniform(150, 1800), 2),
            "payment_terms": random.choice(["Cash", "Net 7", "Net 15", "Net 30", "Net 45"]),
            "delivery_fee": round(random.uniform(0, 250), 2),
            "cold_chain": random.choice([True, True, False]),
            "quality_rating": round(random.uniform(3.8, 5.0), 1),
            "on_time_delivery_percent": round(random.uniform(78, 100), 1),
            "contract_expiry": self._date_from_days(random.randint(30, 540)).isoformat(),
            "kitchen": kitchen,
            "currency": kitchen.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "preferred", "on_hold", "inactive"]),
            "notes": random.choice(["", "Reliable supplier", "Requires 2-day notice", "Cold chain certified", "Provides weekend delivery"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meal Prep Batch")
    def generate_meal_prep_batch(self, kitchen=None, menu_item=None, chef=None, batch_date=None, quantity=None, rejected=None, status=None, overrides=None):
        """Generates a production batch with produced/rejected/available portions, costs, expiry and status.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``menu_item`` (default ``None``): Optional menu item value; the default or a generated value is used when omitted.
        - ``chef`` (default ``None``): Optional chef value; the default or a generated value is used when omitted.
        - ``batch_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``rejected`` (default ``None``): Optional rejected value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_code``, ``kitchen_id``, ``menu_item_id``, ``menu_item_name``, ``chef_id``, ``chef_name``, ``date``, ``batch_number``, ``quantity_produced``, ``quantity_rejected``, ``quantity_available``, ``rejection_percent``, ``cost_per_portion``, ``total_cost``, ``cost_per_available_portion``, ``cook_minutes``, ``labor_minutes``, ``cook_temp_c``, ``blast_chilled_at``, ``packed_by``, ``expiry_date``, ``quality_check_passed``, ``allergen_label_checked``, ``kitchen``, ``menu_item``, ``chef``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meal Prep Batch |
        """
        kitchen = kitchen or self.generate_meal_prep_kitchen()
        menu_item = menu_item or self.generate_meal_prep_menu_item(kitchen=kitchen)
        chef = chef or self.generate_meal_prep_chef(kitchen=kitchen)
        day = date.fromisoformat(str(batch_date)) if batch_date else self._date_from_days(0)
        produced = int(quantity) if quantity is not None else random.randint(20, 600)
        rejects = int(rejected) if rejected is not None else random.randint(0, max(1, produced // 12))
        available = max(0, produced - rejects)
        cost_per_portion = float(menu_item.get("cost_price", 25.0))
        total_cost = round(cost_per_portion * produced, 2)
        labor_minutes = max(15, int(produced / max(1, int(chef.get("meals_per_hour", 60) or 60)) * 60))
        shelf_life = int(menu_item.get("shelf_life_days", 4) or 4)
        record = {
            "batch_id": f"mpb_{secrets.token_hex(4)}",
            "batch_code": f"BATCH-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "menu_item_id": menu_item.get("menu_item_id"),
            "menu_item_name": menu_item.get("name"),
            "chef_id": chef.get("chef_id"),
            "chef_name": chef.get("name"),
            "date": day.isoformat(),
            "batch_number": random.randint(1, 9),
            "quantity_produced": produced,
            "quantity_rejected": rejects,
            "quantity_available": available,
            "rejection_percent": round(rejects / produced * 100.0, 1) if produced else 0.0,
            "cost_per_portion": cost_per_portion,
            "total_cost": total_cost,
            "cost_per_available_portion": round(total_cost / available, 2) if available else total_cost,
            "cook_minutes": random.randint(20, 180),
            "labor_minutes": labor_minutes,
            "cook_temp_c": random.choice([74, 75, 76, 85, 90]),
            "blast_chilled_at": random.choice(["22:10", "22:30", "23:00", "06:00", "06:30"]),
            "packed_by": random.choice(["Line A", "Line B", "Line C", "Manual Packing"]),
            "expiry_date": (day + timedelta(days=shelf_life)).isoformat(),
            "quality_check_passed": random.choice([True, True, True, False]),
            "allergen_label_checked": random.choice([True, True, True, False]),
            "kitchen": kitchen,
            "menu_item": menu_item,
            "chef": chef,
            "currency": kitchen.get("currency", "SAR"),
            "status": status or random.choice(["planned", "in_progress", "packed", "quality_check", "completed", "completed", "rejected_batch"]),
            "notes": random.choice(["", "Quality checked", "Label verified", "Extra portion overage", "Rejected for temperature"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Meal Prep Invoice")
    def generate_meal_prep_invoice(self, kitchen=None, order=None, subscription=None, delivery=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled meal-prep invoice from orders, subscriptions and deliveries.

        Arguments:
        - ``kitchen`` (default ``None``): Optional kitchen value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``delivery`` (default ``None``): Optional delivery value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``kitchen_id``, ``kitchen_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``kitchen``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Meal Prep Invoice |
        """
        kitchen = kitchen or self.generate_meal_prep_kitchen()
        items = []
        if order:
            items.append({"description": f"{order.get('quantity', 1)} x {order.get('menu_item_name', 'Meal')} ({order.get('size', '')})", "quantity": 1, "unit_price": float(order.get("subtotal", 0.0))})
            if float(order.get("delivery_fee", 0.0) or 0.0) > 0:
                items.append({"description": "Order delivery", "quantity": 1, "unit_price": float(order.get("delivery_fee", 0.0))})
        if subscription:
            items.append({"description": f"{subscription.get('plan_type', '')} meal subscription ({subscription.get('weeks', 1)} weeks)", "quantity": 1, "unit_price": float(subscription.get("subtotal", 0.0))})
        if delivery and not order:
            items.append({"description": f"Delivery ({delivery.get('distance_km', 0)} km)", "quantity": 1, "unit_price": float(delivery.get("delivery_fee", 0.0))})
        if not items:
            items.append({"description": "Meal prep order", "quantity": 1, "unit_price": 100.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"mpi2_{secrets.token_hex(4)}",
            "invoice_number": f"INV-MP-{random.randint(100000, 999999)}",
            "kitchen_id": kitchen.get("kitchen_id"),
            "kitchen_name": kitchen.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": kitchen.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Online", "Bank Transfer"]),
            "kitchen": kitchen,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Subscription included", "Order included", "Delivery included"]),
        }
        return self._merge_overrides(record, overrides)
