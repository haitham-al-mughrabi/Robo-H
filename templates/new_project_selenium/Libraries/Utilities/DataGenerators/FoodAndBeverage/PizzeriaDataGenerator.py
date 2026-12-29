import math
import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PizzeriaDataGenerator:
    """
    Robot Framework library for pizzeria test data: pizzerias, chefs, menu
    items, customers, orders, catering orders, subscriptions, suppliers,
    deliveries and invoices.

    Generators are dynamic, derive size and topping pricing, catering
    quantities, delivery fees and invoice totals from linked records and accept
    optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${pizzeria}= | Generate Pizzeria | city=Riyadh |
    | ${pizza}= | Generate Pizza Menu Item | size=Large |
    | ${order}= | Generate Pizza Order | quantity=2 | toppings=Olives |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CRUST_TYPES = ["Classic", "Thin & Crispy", "Thick", "Stuffed Crust", "Whole Wheat", "Gluten-Free", "Cheese Crust", "Detroit Style"]
    TOPPINGS = ["Pepperoni", "Mushrooms", "Olives", "Green Peppers", "Onions", "Beef", "Chicken", "Sausage", "Pineapple", "Jalapenos", "Feta", "Mozzarella", "Tomatoes", "Basil"]
    SIZES = ["Small", "Medium", "Large", "Family", "Personal"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    PIZZERIA_NAMES = ["Forno Rosso", "Bella Pizza", "Al Noor Pizzeria", "Wood Fire", "Crust & Co", "Pizza Corner", "Da Vinci Pizza", "Desert Slice"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PizzeriaDataGenerator.FIRST_NAMES)} {random.choice(PizzeriaDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Pizzeria Crust Types")
    def get_pizzeria_crust_types(self):
        """Returns supported pizza crust types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pizzeria Crust Types |
        """
        return list(self.CRUST_TYPES)

    @keyword("Get Pizzeria Toppings")
    def get_pizzeria_toppings(self):
        """Returns supported pizza toppings.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pizzeria Toppings |
        """
        return list(self.TOPPINGS)

    @keyword("Generate Pizzeria")
    def generate_pizzeria(self, name=None, city=None, status=None, overrides=None):
        """Generates a pizzeria with ovens, staff, sizes, crusts, toppings, services, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``pizzeria_id``, ``pizzeria_code``, ``name``, ``owner_name``, ``head_chef``, ``store_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``branches_count``, ``ovens_count``, ``oven_types``, ``chefs_count``, ``staff_count``, ``seating_capacity``, ``sizes``, ``crust_types``, ``toppings``, ``daily_capacity_orders``, ``dine_in``, ``delivery_service``, ``pickup_service``, ``catering_service``, ``vegan_options``, ``gluten_free_options``, ``halal_certified``, ``delivery_radius_km``, ``average_delivery_minutes``, ``opening_hours``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pizzeria |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.PIZZERIA_NAMES)} {city}"
        record = {
            "pizzeria_id": f"piz_{secrets.token_hex(4)}",
            "pizzeria_code": f"PIZ-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "head_chef": self._person(),
            "store_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"orders_{secrets.token_hex(3)}@pizzeria.example.sa",
            "website": f"https://www.pizzeria_{secrets.token_hex(2)}.example.sa",
            "branches_count": random.randint(1, 25),
            "ovens_count": random.randint(1, 10),
            "oven_types": random.sample(["Wood-fired", "Gas Deck", "Electric Deck", "Conveyor", "Stone Oven"], k=random.randint(1, 3)),
            "chefs_count": random.randint(2, 30),
            "staff_count": random.randint(5, 90),
            "seating_capacity": random.randint(0, 160),
            "sizes": list(self.SIZES),
            "crust_types": random.sample(self.CRUST_TYPES, k=random.randint(4, 6)),
            "toppings": random.sample(self.TOPPINGS, k=random.randint(8, 14)),
            "daily_capacity_orders": random.randint(60, 600),
            "dine_in": random.choice([True, True, False]),
            "delivery_service": random.choice([True, True, True]),
            "pickup_service": True,
            "catering_service": random.choice([True, True, False]),
            "vegan_options": random.choice([True, True, False]),
            "gluten_free_options": "Gluten-Free" in random.sample(self.CRUST_TYPES, k=4),
            "halal_certified": True,
            "delivery_radius_km": random.randint(3, 40),
            "average_delivery_minutes": random.randint(20, 60),
            "opening_hours": random.choice(["11:00-23:00", "11:30-00:00", "10:00-02:00", "12:00-23:30"]),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2500),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "closing_soon", "maintenance", "closed"]),
            "notes": random.choice(["", "Wood-fired oven", "Family recipe", "Catering available", "Late-night delivery"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pizza Chef")
    def generate_pizza_chef(self, pizzeria=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a pizza chef with specialty, certifications, shift, experience, hourly rate and status.

        Arguments:
        - ``pizzeria`` (default ``None``): Optional pizzeria value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``chef_id``, ``chef_code``, ``pizzeria_id``, ``pizzeria_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``shift``, ``pizzas_per_hour``, ``languages``, ``hourly_rate``, ``rating``, ``pizzeria``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pizza Chef |
        """
        pizzeria = pizzeria or self.generate_pizzeria()
        name = name or self._person()
        record = {
            "chef_id": f"pizc_{secrets.token_hex(4)}",
            "chef_code": f"CHEF-{random.randint(10000, 99999)}",
            "pizzeria_id": pizzeria.get("pizzeria_id"),
            "pizzeria_name": pizzeria.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@chef.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Neapolitan", "Detroit Style", "Roman", "Sourdough Crust", "Stuffed Crust", "Vegan Pizzas", "Wood-fired", "Catering"]),
            "certifications": random.sample(["Food Safety Level 1", "Food Safety Level 2", "HACCP", "Pizza Chef Diploma", "Baking Diploma", "First Aid"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 26),
            "shift": random.choice(["Morning", "Evening", "Night", "Rotating"]),
            "pizzas_per_hour": random.randint(8, 45),
            "languages": random.sample(["Arabic", "English", "Italian", "Turkish", "Hindi"], k=random.randint(1, 3)),
            "hourly_rate": round(random.uniform(50, 220), 2),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "pizzeria": pizzeria,
            "status": status or random.choice(["active", "active", "active", "on_shift", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Wood-fired expert", "Dough specialist", "Fast hand stretcher", "Catering lead"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pizza Menu Item")
    def generate_pizza_menu_item(self, pizzeria=None, name=None, size=None, crust=None, price=None, overrides=None):
        """Generates a pizza menu item with size, crust, toppings, allergens, cost, margin and price.

        Arguments:
        - ``pizzeria`` (default ``None``): Optional pizzeria value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``crust`` (default ``None``): Optional crust value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``menu_item_id``, ``sku``, ``pizzeria_id``, ``pizzeria_name``, ``name``, ``size``, ``crust``, ``base_price``, ``toppings``, ``extra_toppings_count``, ``unit_price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``cheese``, ``sauce``, ``allergens``, ``calories_per_slice``, ``slices``, ``is_vegetarian``, ``is_vegan``, ``is_spicy``, ``prep_minutes``, ``stock_available``, ``monthly_orders``, ``pizzeria``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pizza Menu Item |
        """
        pizzeria = pizzeria or self.generate_pizzeria()
        size = size if size in self.SIZES else random.choice(self.SIZES)
        crust = crust or random.choice(pizzeria.get("crust_types", self.CRUST_TYPES))
        default_toppings = random.sample(pizzeria.get("toppings", self.TOPPINGS), k=min(len(pizzeria.get("toppings", self.TOPPINGS)), random.randint(2, 5)))
        name = name or f"{random.choice(['Margherita', 'Pepperoni', 'BBQ Chicken', 'Four Cheese', 'Veggie', 'Beef Supreme', 'Hawaiian', 'Truffle Mushroom'])} {size}"
        base = {"Personal": 22.0, "Small": 28.0, "Medium": 38.0, "Large": 48.0, "Family": 62.0}.get(size, 40.0)
        computed = round(base + max(0, len(default_toppings) - 2) * 5.0 + (6.0 if crust in ("Stuffed Crust", "Gluten-Free", "Cheese Crust") else 0.0), 2)
        unit_price = float(price) if price is not None else computed
        cost = round(unit_price * random.uniform(0.35, 0.58), 2)
        record = {
            "menu_item_id": f"pizmi_{secrets.token_hex(4)}",
            "sku": f"PIZ-{random.randint(1000, 9999)}",
            "pizzeria_id": pizzeria.get("pizzeria_id"),
            "pizzeria_name": pizzeria.get("name"),
            "name": name,
            "size": size,
            "crust": crust,
            "base_price": base,
            "toppings": default_toppings,
            "extra_toppings_count": max(0, len(default_toppings) - 2),
            "unit_price": unit_price,
            "cost_price": cost,
            "margin_amount": round(unit_price - cost, 2),
            "margin_percent": round((unit_price - cost) / unit_price * 100.0, 1) if unit_price else 0.0,
            "cheese": random.choice(["Mozzarella", "Feta", "Cheddar Blend", "Vegan Cheese", "Buffalo Mozzarella"]),
            "sauce": random.choice(["Tomato", "White Garlic", "Pesto", "BBQ", "Spicy Arrabbiata"]),
            "allergens": random.sample(["Gluten", "Dairy", "Nuts", "Soy", "Eggs"], k=random.randint(1, 3)),
            "calories_per_slice": random.randint(140, 380),
            "slices": random.choice([4, 6, 8, 10, 12]),
            "is_vegetarian": random.choice([True, True, False]),
            "is_vegan": random.choice([False, False, True]),
            "is_spicy": random.choice([False, False, True]),
            "prep_minutes": random.randint(8, 25),
            "stock_available": random.choice([True, True, True, False]),
            "monthly_orders": random.randint(10, 3000),
            "pizzeria": pizzeria,
            "currency": pizzeria.get("currency", "SAR"),
            "status": random.choice(["available", "available", "available", "limited", "seasonal", "sold_out", "discontinued"]),
            "notes": random.choice(["", "Best seller", "New recipe", "Spicy option", "Vegan friendly", "Chef special"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pizzeria Customer")
    def generate_pizzeria_customer(self, pizzeria=None, name=None, customer_type=None, status=None, overrides=None):
        """Generates a pizzeria customer with contact, preferences, address, loyalty and status.

        Arguments:
        - ``pizzeria`` (default ``None``): Optional pizzeria value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``pizzeria_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``address``, ``building_number``, ``apartment``, ``delivery_notes``, ``favorite_size``, ``favorite_toppings``, ``preferred_crust``, ``allergies``, ``orders_count``, ``lifetime_spend``, ``loyalty_points``, ``loyalty_tier``, ``preferred_contact``, ``pizzeria``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pizzeria Customer |
        """
        pizzeria = pizzeria or self.generate_pizzeria()
        name = name or self._person()
        record = {
            "customer_id": f"pizcu_{secrets.token_hex(4)}",
            "customer_code": f"CUST-{random.randint(100000, 999999)}",
            "pizzeria_id": pizzeria.get("pizzeria_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@customer.example.sa",
            "customer_type": customer_type or random.choice(["Individual", "Individual", "Family", "Corporate", "Office", "School", "Event Planner"]),
            "city": pizzeria.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'North Street'])}",
            "building_number": str(random.randint(1, 999)),
            "apartment": str(random.randint(1, 60)),
            "delivery_notes": random.choice(["", "Ring bell twice", "Call on arrival", "Leave at door", "Gate code 1234"]),
            "favorite_size": random.choice(self.SIZES),
            "favorite_toppings": random.sample(self.TOPPINGS, k=random.randint(1, 4)),
            "preferred_crust": random.choice(self.CRUST_TYPES),
            "allergies": random.sample(["Gluten", "Dairy", "Nuts", "Soy"], k=random.randint(0, 2)),
            "orders_count": random.randint(1, 300),
            "lifetime_spend": round(random.uniform(40, 15000), 2),
            "loyalty_points": random.randint(0, 1800),
            "loyalty_tier": random.choice(["Bronze", "Silver", "Gold", "Platinum"]),
            "preferred_contact": random.choice(["WhatsApp", "Phone", "App", "SMS"]),
            "pizzeria": pizzeria,
            "currency": pizzeria.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "new", "vip", "inactive"]),
            "notes": random.choice(["", "Repeat customer", "Corporate account", "Prefers thin crust", "No onions"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pizza Order")
    def generate_pizza_order(self, pizzeria=None, menu_item=None, customer=None, quantity=None, size=None, toppings=None, order_date=None, status=None, overrides=None):
        """Generates a pizza order with size, toppings, unit price, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``pizzeria`` (default ``None``): Optional pizzeria value; the default or a generated value is used when omitted.
        - ``menu_item`` (default ``None``): Optional menu item value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``toppings`` (default ``None``): Optional toppings value; the default or a generated value is used when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``pizzeria_id``, ``pizzeria_name``, ``customer_id``, ``customer_name``, ``menu_item_id``, ``menu_item_name``, ``size``, ``crust``, ``extra_toppings``, ``quantity``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``order_time``, ``estimated_ready_minutes``, ``fulfillment``, ``payment_method``, ``paid``, ``cutlery``, ``notes``, ``pizzeria``, ``menu_item``, ``customer``, ``currency``, ``status``.

        Example:
        | ${result}= | Generate Pizza Order |
        """
        pizzeria = pizzeria or self.generate_pizzeria()
        menu_item = menu_item or self.generate_pizza_menu_item(pizzeria=pizzeria)
        customer = customer or self.generate_pizzeria_customer(pizzeria=pizzeria)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        qty = int(quantity) if quantity is not None else random.randint(1, 6)
        chosen_size = size if size in self.SIZES else menu_item.get("size", "Medium")
        if toppings is None:
            extra = []
        elif isinstance(toppings, (list, tuple)):
            extra = [str(t) for t in toppings]
        else:
            extra = [t.strip() for t in str(toppings).split(",") if t.strip()]
        base = float(menu_item.get("unit_price", 38.0))
        size_factor = {"Personal": 0.65, "Small": 0.8, "Medium": 1.0, "Large": 1.25, "Family": 1.55}.get(chosen_size, 1.0)
        unit_price = round(base * size_factor + len(extra) * 5.0, 2)
        subtotal = round(unit_price * qty, 2)
        discount_pct = 10 if qty >= 4 or subtotal >= 150 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        delivery = round(random.choice([0, 10, 15, 20]), 2)
        vat = round((subtotal - discount + delivery) * 0.15, 2)
        record = {
            "order_id": f"pizo_{secrets.token_hex(4)}",
            "order_number": f"ORD-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "pizzeria_id": pizzeria.get("pizzeria_id"),
            "pizzeria_name": pizzeria.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "menu_item_id": menu_item.get("menu_item_id"),
            "menu_item_name": menu_item.get("name"),
            "size": chosen_size,
            "crust": menu_item.get("crust"),
            "extra_toppings": extra,
            "quantity": qty,
            "unit_price": unit_price,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "delivery_fee": delivery,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + delivery + vat, 2),
            "order_date": day.isoformat(),
            "order_time": random.choice(["11:30", "12:30", "13:30", "18:00", "19:30", "21:00", "23:00"]),
            "estimated_ready_minutes": random.randint(15, 50),
            "fulfillment": random.choice(["Delivery", "Delivery", "Pickup", "Dine-in"]),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Online"]),
            "paid": random.choice([True, True, False]),
            "cutlery": random.choice([True, False]),
            "notes": random.choice(["", "Extra cheese", "No onions", "Well done", "Slice before boxing"]),
            "pizzeria": pizzeria,
            "menu_item": menu_item,
            "customer": customer,
            "currency": pizzeria.get("currency", "SAR"),
            "status": status or random.choice(["placed", "placed", "confirmed", "preparing", "baking", "out_for_delivery", "completed", "completed", "cancelled"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pizza Catering Order")
    def generate_pizza_catering_order(self, pizzeria=None, customer=None, menu_item=None, guests=None, event_date=None, status=None, overrides=None):
        """Generates a catering order with guest count, pizzas required, subtotal, delivery, service, VAT and total.

        Arguments:
        - ``pizzeria`` (default ``None``): Optional pizzeria value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``menu_item`` (default ``None``): Optional menu item value; the default or a generated value is used when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``catering_id``, ``catering_code``, ``pizzeria_id``, ``pizzeria_name``, ``customer_id``, ``customer_name``, ``menu_item_id``, ``menu_item_name``, ``guests``, ``pizzas_count``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``service_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``event_date``, ``delivery_time``, ``venue``, ``setup_required``, ``plates_and_napkins``, ``tasting_done``, ``pizzeria``, ``customer``, ``menu_item``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pizza Catering Order |
        """
        pizzeria = pizzeria or self.generate_pizzeria()
        customer = customer or self.generate_pizzeria_customer(pizzeria=pizzeria)
        menu_item = menu_item or self.generate_pizza_menu_item(pizzeria=pizzeria, size="Family")
        day = date.fromisoformat(str(event_date)) if event_date else self._date_from_days(None)
        guest_count = int(guests) if guests is not None else random.choice([20, 30, 50, 80, 120, 200])
        pizzas = max(1, math.ceil(guest_count / 2.5))
        unit = float(menu_item.get("unit_price", 60.0))
        subtotal = round(unit * pizzas, 2)
        discount_pct = 15 if guest_count >= 120 else (10 if guest_count >= 80 else (5 if guest_count >= 40 else 0))
        discount = round(subtotal * discount_pct / 100.0, 2)
        delivery = round(random.uniform(0, 200), 2)
        service = round((subtotal - discount) * 0.05, 2)
        vat = round((subtotal - discount + delivery + service) * 0.15, 2)
        record = {
            "catering_id": f"pizcat_{secrets.token_hex(4)}",
            "catering_code": f"CAT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "pizzeria_id": pizzeria.get("pizzeria_id"),
            "pizzeria_name": pizzeria.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "menu_item_id": menu_item.get("menu_item_id"),
            "menu_item_name": menu_item.get("name"),
            "guests": guest_count,
            "pizzas_count": pizzas,
            "unit_price": unit,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "delivery_fee": delivery,
            "service_fee": service,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + delivery + service + vat, 2),
            "event_date": day.isoformat(),
            "delivery_time": random.choice(["11:00", "12:00", "13:00", "17:00", "18:00", "19:00"]),
            "venue": random.choice(["Riyadh Front", "Company HQ", "School Hall", "Family Villa", "Convention Center", "University Campus"]),
            "setup_required": random.choice([True, True, False]),
            "plates_and_napkins": random.choice([True, True, False]),
            "tasting_done": random.choice([True, False]),
            "pizzeria": pizzeria,
            "customer": customer,
            "menu_item": menu_item,
            "currency": pizzeria.get("currency", "SAR"),
            "status": status or random.choice(["requested", "quoted", "confirmed", "confirmed", "preparing", "out_for_delivery", "completed", "cancelled"]),
            "notes": random.choice(["", "Mixed toppings", "Setup at venue", "Invoice required", "Call site manager"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pizzeria Subscription")
    def generate_pizzeria_subscription(self, pizzeria=None, customer=None, plan=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a pizza subscription with plan, weekly pizzas, discount, VAT, total and remaining deliveries.

        Arguments:
        - ``pizzeria`` (default ``None``): Optional pizzeria value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``pizzeria_id``, ``pizzeria_name``, ``customer_id``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``deliveries_per_week``, ``deliveries_included``, ``deliveries_used``, ``deliveries_remaining``, ``pizzas_per_delivery``, ``price_per_delivery``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``delivery_day``, ``delivery_window``, ``pause_allowed``, ``auto_renew``, ``pizzeria``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pizzeria Subscription |
        """
        pizzeria = pizzeria or self.generate_pizzeria()
        customer = customer or self.generate_pizzeria_customer(pizzeria=pizzeria)
        plan = plan or random.choice(["Pizza Night Weekly", "Friday Family Box", "Office Lunch Plan", "Two Pizzas Weekly", "Date Night Plan", "Student Plan"])
        duration = int(months) if months is not None else random.choice([1, 3, 6, 12])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        per_week = random.choice([1, 2, 3, 4])
        per_delivery = round(random.uniform(70, 180), 2)
        deliveries_total = int(duration * 4.3 * per_week)
        subtotal = round(per_delivery * deliveries_total, 2)
        discount_pct = 12 if duration >= 6 else (5 if duration >= 3 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "subscription_id": f"pizsub_{secrets.token_hex(4)}",
            "subscription_number": f"SUB-{random.randint(100000, 999999)}",
            "pizzeria_id": pizzeria.get("pizzeria_id"),
            "pizzeria_name": pizzeria.get("name"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "plan": plan,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "deliveries_per_week": per_week,
            "deliveries_included": deliveries_total,
            "deliveries_used": random.randint(0, deliveries_total),
            "deliveries_remaining": 0,
            "pizzas_per_delivery": random.randint(1, 4),
            "price_per_delivery": per_delivery,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "delivery_day": random.choice(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]),
            "delivery_window": random.choice(["18:00-20:00", "19:00-21:00", "12:00-14:00", "20:00-22:00"]),
            "pause_allowed": random.choice([True, True, False]),
            "auto_renew": random.choice([True, False]),
            "pizzeria": pizzeria,
            "customer": customer,
            "currency": pizzeria.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "paused", "pending", "expired", "cancelled"]),
            "notes": random.choice(["", "No onions", "Extra cheese on sides", "Weekend pause approved", "Auto-renew enabled"]),
        }
        record["deliveries_remaining"] = max(0, deliveries_total - int(record["deliveries_used"]))
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pizzeria Supplier")
    def generate_pizzeria_supplier(self, pizzeria=None, name=None, category=None, status=None, overrides=None):
        """Generates a pizzeria supplier with category, products, lead time, payment terms and rating.

        Arguments:
        - ``pizzeria`` (default ``None``): Optional pizzeria value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``supplier_id``, ``supplier_code``, ``pizzeria_id``, ``name``, ``contact_person``, ``email``, ``phone``, ``category``, ``products_supplied``, ``city``, ``lead_time_days``, ``minimum_order``, ``payment_terms``, ``delivery_fee``, ``quality_rating``, ``on_time_delivery_percent``, ``contract_expiry``, ``pizzeria``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pizzeria Supplier |
        """
        pizzeria = pizzeria or self.generate_pizzeria()
        name = name or random.choice(["Gulf Flour Mills", "Fresh Dairy Co", "Mediterranean Foods", "Italian Cheese Import", "Saudi Packaging", "Green Valley Produce", "Prime Meat Supply"])
        record = {
            "supplier_id": f"pizs_{secrets.token_hex(4)}",
            "supplier_code": f"SUPP-{random.randint(1000, 9999)}",
            "pizzeria_id": pizzeria.get("pizzeria_id"),
            "name": name,
            "contact_person": self._person(),
            "email": f"orders_{secrets.token_hex(3)}@supplier.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "category": category or random.choice(["Flour & Dough", "Cheese & Dairy", "Tomato & Sauce", "Toppings", "Meat & Poultry", "Packaging", "Beverages", "Cleaning Supplies"]),
            "products_supplied": random.sample(["Flour", "Mozzarella", "Tomato Sauce", "Pepperoni", "Olives", "Mushrooms", "Pizza Boxes", "Basil", "Olive Oil", "Yeast"], k=random.randint(2, 5)),
            "city": random.choice(self.CITIES),
            "lead_time_days": random.randint(1, 10),
            "minimum_order": round(random.uniform(100, 1200), 2),
            "payment_terms": random.choice(["Cash", "Net 7", "Net 15", "Net 30", "Net 45"]),
            "delivery_fee": round(random.uniform(0, 220), 2),
            "quality_rating": round(random.uniform(3.8, 5.0), 1),
            "on_time_delivery_percent": round(random.uniform(78, 100), 1),
            "contract_expiry": self._date_from_days(random.randint(30, 540)).isoformat(),
            "pizzeria": pizzeria,
            "currency": pizzeria.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "preferred", "on_hold", "inactive"]),
            "notes": random.choice(["", "Reliable supplier", "Requires 2-day notice", "Imported cheese", "Provides weekend delivery"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pizza Delivery")
    def generate_pizza_delivery(self, pizzeria=None, order=None, driver=None, delivery_date=None, status=None, overrides=None):
        """Generates a delivery record with driver, distance, fee, timings, tip and status.

        Arguments:
        - ``pizzeria`` (default ``None``): Optional pizzeria value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``pizzeria_id``, ``order_id``, ``order_number``, ``customer_id``, ``customer_name``, ``driver_name``, ``date``, ``dispatch_time``, ``distance_km``, ``estimated_minutes``, ``actual_minutes``, ``delivery_fee``, ``tip``, ``total_collected``, ``vehicle``, ``contactless``, ``temperature_ok``, ``pizzeria``, ``order``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pizza Delivery |
        """
        pizzeria = pizzeria or self.generate_pizzeria()
        order = order or self.generate_pizza_order(pizzeria=pizzeria)
        driver = driver or self._person()
        day = date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0)
        distance = round(random.uniform(1.5, 18.0), 1)
        fee = float(order.get("delivery_fee", 15.0))
        tip = round(random.choice([0, 5, 10, 15, 20]), 2)
        record = {
            "delivery_id": f"pizd_{secrets.token_hex(4)}",
            "delivery_code": f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "pizzeria_id": pizzeria.get("pizzeria_id"),
            "order_id": order.get("order_id"),
            "order_number": order.get("order_number"),
            "customer_id": order.get("customer_id"),
            "customer_name": order.get("customer_name"),
            "driver_name": driver,
            "date": day.isoformat(),
            "dispatch_time": random.choice(["12:05", "13:10", "18:15", "19:20", "20:25", "21:30"]),
            "distance_km": distance,
            "estimated_minutes": random.randint(15, 45),
            "actual_minutes": random.randint(15, 60),
            "delivery_fee": fee,
            "tip": tip,
            "total_collected": round(fee + tip, 2),
            "vehicle": random.choice(["Motorbike", "Car", "Scooter", "Bicycle"]),
            "contactless": random.choice([True, True, False]),
            "temperature_ok": random.choice([True, True, True, False]),
            "pizzeria": pizzeria,
            "order": order,
            "currency": pizzeria.get("currency", "SAR"),
            "status": status or random.choice(["assigned", "on_the_way", "delivered", "delivered", "delivered", "delayed", "failed", "cancelled"]),
            "notes": random.choice(["", "Customer called", "Wrong apartment reported", "Delivered hot", "Left with security"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Pizzeria Invoice")
    def generate_pizzeria_invoice(self, pizzeria=None, order=None, catering_order=None, subscription=None, delivery=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled pizzeria invoice from orders, catering, subscriptions and deliveries.

        Arguments:
        - ``pizzeria`` (default ``None``): Optional pizzeria value; the default or a generated value is used when omitted.
        - ``order`` (default ``None``): Optional order value; the default or a generated value is used when omitted.
        - ``catering_order`` (default ``None``): Optional catering order value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``delivery`` (default ``None``): Optional delivery value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``pizzeria_id``, ``pizzeria_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``pizzeria``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pizzeria Invoice |
        """
        pizzeria = pizzeria or self.generate_pizzeria()
        items = []
        if order:
            items.append({"description": f"{order.get('quantity', 1)} x {order.get('menu_item_name', 'Pizza')} ({order.get('size', '')})", "quantity": 1, "unit_price": float(order.get("subtotal", 0.0))})
        if catering_order:
            items.append({"description": f"Catering: {catering_order.get('pizzas_count', 0)} pizzas for {catering_order.get('guests', 0)} guests", "quantity": 1, "unit_price": float(catering_order.get("subtotal", 0.0))})
            for label, key in (("Catering delivery", "delivery_fee"), ("Catering service", "service_fee")):
                if float(catering_order.get(key, 0.0) or 0.0) > 0:
                    items.append({"description": label, "quantity": 1, "unit_price": float(catering_order.get(key, 0.0))})
        if subscription:
            items.append({"description": f"Subscription: {subscription.get('plan', '')}", "quantity": 1, "unit_price": float(subscription.get("subtotal", 0.0))})
        if delivery:
            items.append({"description": f"Delivery fee ({delivery.get('distance_km', 0)} km)", "quantity": 1, "unit_price": float(delivery.get("delivery_fee", 0.0))})
        if not items:
            items.append({"description": "Pizzeria order", "quantity": 1, "unit_price": 50.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"pizi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-PIZ-{random.randint(100000, 999999)}",
            "pizzeria_id": pizzeria.get("pizzeria_id"),
            "pizzeria_name": pizzeria.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": pizzeria.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Bank Transfer"]),
            "pizzeria": pizzeria,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Order included", "Catering included", "Delivery included"]),
        }
        return self._merge_overrides(record, overrides)
